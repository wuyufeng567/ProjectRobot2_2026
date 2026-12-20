#!/usr/bin/env python3
"""Create and verify SHA-256 manifests for stored face data.

The utility is deliberately small and uses only the Python standard library.
It can hash individual files or whole folders, for example:

    python face_hash.py create face-recognition/config1.json ^
        face-recognition/repo1.bin --manifest face_hashes.json

    python face_hash.py verify face_hashes.json

The manifest stores a relative path, the file size and the SHA-256 digest
for every protected face-data file. A hash is an integrity check, not
encryption and not a replacement for the face template used by the
recognition system.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import os
from pathlib import Path
from typing import Iterable, List, Sequence

BUFFER_SIZE = 1024 * 1024
MANIFEST_VERSION = 1


def sha256_file(path: Path) -> str:
    """Return the lowercase hexadecimal SHA-256 digest of *path*."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            block = stream.read(BUFFER_SIZE)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def _iter_files(inputs: Sequence[Path]) -> Iterable[Path]:
    for item in inputs:
        if item.is_dir():
            for child in sorted(item.rglob("*")):
                if child.is_file():
                    yield child
        elif item.is_file():
            yield item
        else:
            raise FileNotFoundError(f"Input path does not exist: {item}")


def _stored_path(path: Path, manifest_dir: Path) -> str:
    """Store a portable path relative to the manifest when possible."""
    try:
        relative = os.path.relpath(path.resolve(), manifest_dir.resolve())
    except ValueError:
        return str(path.resolve())
    return relative.replace(os.sep, "/")


def create_manifest(
    inputs: Sequence[Path], manifest_path: Path
) -> dict:
    """Hash all input files and write a JSON manifest.

    Existing manifest files are replaced. Duplicate files reached through
    overlapping folder arguments are hashed only once.
    """
    manifest_path = manifest_path.resolve()
    manifest_dir = manifest_path.parent
    manifest_dir.mkdir(parents=True, exist_ok=True)

    seen = set()
    records: List[dict] = []
    for path in _iter_files(inputs):
        resolved = path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        records.append(
            {
                "path": _stored_path(resolved, manifest_dir),
                "size": resolved.stat().st_size,
                "sha256": sha256_file(resolved),
            }
        )

    if not records:
        raise ValueError("No input files were found.")

    records.sort(key=lambda item: item["path"].lower())
    manifest = {
        "algorithm": "SHA-256",
        "version": MANIFEST_VERSION,
        "created_utc": _dt.datetime.now(_dt.timezone.utc)
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z"),
        "file_count": len(records),
        "files": records,
    }
    manifest_path.write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def verify_manifest(manifest_path: Path) -> tuple[bool, List[str]]:
    """Recompute the digests in *manifest_path* and report mismatches."""
    manifest_path = manifest_path.resolve()
    manifest_dir = manifest_path.parent
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    messages: List[str] = []

    if manifest.get("algorithm") != "SHA-256":
        messages.append(
            "Unsupported algorithm in manifest: "
            f"{manifest.get('algorithm')!r}"
        )
        return False, messages

    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        messages.append("The manifest does not contain a file list.")
        return False, messages

    ok = True
    for record in files:
        relative = record.get("path")
        expected = record.get("sha256")
        if not isinstance(relative, str) or not isinstance(expected, str):
            messages.append("Malformed manifest record: " f"{record!r}")
            ok = False
            continue

        file_path = (manifest_dir / relative).resolve()
        if not file_path.is_file():
            messages.append(f"MISSING  {relative}")
            ok = False
            continue

        actual = sha256_file(file_path)
        if actual.lower() != expected.lower():
            messages.append(
                f"MISMATCH {relative}\n"
                f"  expected: {expected}\n"
                f"  actual:   {actual}"
            )
            ok = False
        else:
            messages.append(f"OK       {relative}")

    if manifest.get("file_count") not in (None, len(files)):
        messages.append(
            "Warning: file_count in the manifest does not match the file list."
        )
        ok = False
    return ok, messages


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create or verify a SHA-256 manifest for face data."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    create_parser = subparsers.add_parser(
        "create", help="create a new manifest from files or folders"
    )
    create_parser.add_argument(
        "inputs", nargs="+", type=Path, help="files or folders to protect"
    )
    create_parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("face_hashes.json"),
        help="output manifest path (default: face_hashes.json)",
    )

    verify_parser = subparsers.add_parser(
        "verify", help="verify the files listed in an existing manifest"
    )
    verify_parser.add_argument(
        "manifest",
        type=Path,
        nargs="?",
        default=Path("face_hashes.json"),
        help="manifest path (default: face_hashes.json)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)

    if args.command == "create":
        manifest = create_manifest(args.inputs, args.manifest)
        print(
            f"Created {args.manifest} with {manifest['file_count']} "
            "SHA-256 digests."
        )
        return 0

    if args.command == "verify":
        ok, messages = verify_manifest(args.manifest)
        print("\n".join(messages))
        print("RESULT: VERIFIED" if ok else "RESULT: FAILED")
        return 0 if ok else 1

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
