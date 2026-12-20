# Project Robot2: Face Recognition with a micro:bit Robot

Project Semester 5 (IoT) submission package by Yufeng Wu.

The robot enrols two faces, displays the matching number on the micro:bit 5 x 5
LED matrix, and verifies the integrity of stored face data with a SHA-256
manifest.

## Contents

- `01_Tech_Report/` - technical report (PDF and editable DOCX). It includes the
  Agile process, implementation, GitHub section, the Socio-Technical Analysis
  Report (Appendix A), the Career Development Plan (Appendix B) and source code
  (Appendix C).
- `02_Socio-Technical_Analysis_Report/` - standalone Socio-Technical Analysis
  Report (DOCX and PDF).
- `03_Career_Development_Plan/` - standalone Career Development Plan (DOCX and
  PDF).
- `04_Presentation/` - PowerPoint presentation, its PDF preview and the
  three-minute presentation script.
- `05_Agile_Artifacts/` - burndown chart, product backlog, sprint plan and
  overview workbook.
- `06_Source_Code/` - face-data protection utility, micro:bit control program
  and source-code README.

## Demo video

https://m.bilibili.com/video/BV1VGUHzsEyG

## Source code

`06_Source_Code/face_hash.py` creates and verifies SHA-256 manifests for stored
face data. It uses only the Python standard library.

```powershell
python face_hash.py create face-recognition --manifest face_hashes.json
python face_hash.py verify face_hashes.json
```

The utility performs an integrity check. It is not encryption and it does not
replace the face template used by the recognition system.

The micro:bit control program is
`06_Source_Code/robot/robot_face_numbers.py`. It reads face ID lines over UART
from the vision sensor and displays the mapped number on the LED matrix.
