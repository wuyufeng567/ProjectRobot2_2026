# Project Robot2 - Source Code

## face_hash.py

`face_hash.py` is a small Python 3 command-line utility that creates and
verifies SHA-256 manifests for stored face data. It uses only the Python
standard library.

Examples:

```powershell
python face_hash.py create face-recognition --manifest face_hashes.json
python face_hash.py verify face_hashes.json
```

The `create` command accepts files or folders. It writes a JSON manifest with
the relative path, file size and SHA-256 digest of every protected file. The
`verify` command recomputes the digests and reports `OK`, `MISSING` or
`MISMATCH` for each file, followed by `RESULT: VERIFIED` or `RESULT: FAILED`.

The utility performs an integrity check. It is not encryption and it does not
replace the face template used by the recognition system.

## robot/ control program

The micro:bit control program is maintained in the project GitHub repository
under `robot/`. Add the final control program file(s) to this folder before
submission if the assessor requires the robot code to be submitted as a
separate source file. The report already contains the core face-to-number
mapping in Section 3.4 and a labelled space for the complete listing in
Appendix C.
