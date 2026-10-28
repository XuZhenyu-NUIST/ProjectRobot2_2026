# Project Robot2 鈥?Face Recognition with a micro:bit Robot

An offline face-recognition robot built for Project Semester 5 (IoT). A Yahboom K210
AI camera module detects and recognises faces, and a micro:bit V2 on a two-wheel
chassis shows the recognised person's number on its 5x5 LED matrix.

The project was developed with Scrum in four short sprints; the sprint plan, test log
and design decisions are documented in the technical report.

## Highlights

- Everything runs on the two boards: no network, no cloud service, no mobile app.
- Enrolment is one button press: the person looks at the camera and presses BOOT on
  the K210 module. Five frames are averaged into one template.
- Only 196-value feature vectors are stored on the SD card (`/sd/faces.json`). No
  photographs, no names, no timestamps. Deleting that one file erases all data.
- The serial messages (`$08Y01,#`, `$08N,#`, `#`) are the same format that the Yahboom
  MakeCode extension expects, so the micro:bit side also works with block programming.

## Repository layout

```
k210/k210_face.py          K210 program (copy to the SD card as /main.py)
microbit/microbit_face.py  micro:bit MicroPython program
docs/wiring.md             wiring, power and assembly notes
docs/models.md             the three kmodels, their source and load paths
docs/flashing.md           what to do when Mu fails to flash the micro:bit
docs/test-log.md           test record (T01-T12)
docs/images/               wiring diagram and screenshots used in the report
```

## Hardware

| Item | Qty | Notes |
|---|---|---|
| Yahboom K210 AI camera module | 1 | Kendryte K210, OV2640, 2.4" LCD, BOOT button |
| micro:bit V2 | 1 | nRF52833, MicroPython v1.15 |
| micro:bit motor driver board | 1 | carries the micro:bit and the battery holder |
| Robot chassis with 2 TT motors | 1 | wheels and caster included |
| microSD card, 16 GB | 1 | FAT32; holds `/sd/KPU` models and `/sd/faces.json` |
| 18650 batteries and holder | 2 + 1 | motors and boards |
| Jumper wires (female-female) | 3 | TX, RX, GND |
| USB cable | 1 | flashing and serial console |

## Status

Detection and serial output are not implemented yet.

