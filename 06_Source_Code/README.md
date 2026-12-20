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

`robot/robot_face_numbers.py` is the micro:bit MicroPython controller. It
reads one face ID per line over UART from the AI vision sensor, maps ID1 to
`1`, ID2 to `2`, and any unknown or invalid input to `0`, then displays the
digit on the LED matrix. The complete program is also reproduced in Appendix C
of the technical report.
