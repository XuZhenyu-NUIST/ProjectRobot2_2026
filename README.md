# Project Robot2 — Face Recognition with a micro:bit Robot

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

## Wiring

| K210 pin | Signal | micro:bit pin | Comment |
|---|---|---|---|
| IO8 | UART1 TX (3.3 V) | P2 | data from the K210 to the micro:bit |
| IO6 | UART1 RX (3.3 V) | P1 | data from the micro:bit (not used yet) |
| GND | ground | GND | required, otherwise the serial line is random |
| 5 V | power | 3V pin (optional) | normally the boards are powered separately |

Both boards run at 3.3 V logic and 115200 baud, 8N1, so no level shifter is needed.
They must share a ground even when they are powered from different batteries.

## How it works

1. **Detection.** A YOLOv2 network (`face_detect_320x240.kmodel`) runs on the K210
   KPU at 320x240 and returns bounding boxes with a confidence score. Boxes below
   the 0.7 confidence threshold or smaller than 20x20 pixels are ignored.
2. **Alignment.** A five-point landmark network (`ld5.kmodel`) finds both eyes, the
   nose and both mouth corners. An affine transform maps the crop onto a fixed
   64x64 template, so head rotation, scale and position are removed.
3. **Feature extraction.** The aligned face goes through `feature_extraction.kmodel`,
   which produces a 196-dimensional vector. The vector is compared with every stored
   template with `feature_compare` (similarity 0-100); the best score above 80.5 is
   accepted.
4. **Output.** The K210 sends the result over UART1; the micro:bit parses the message
   and shows the number, an X for an unknown face, or clears the display after four
   seconds without data.

## Serial protocol

| Message | Meaning |
|---|---|
| `$08Y01,#` | known face, ID 1 (`Y` = recognised, two digits = ID) |
| `$08N,#` | a face is visible but not enrolled |
| `#` | no face in view (also sent as a heartbeat about once a second) |

Messages start with `$`, carry a two-character class (`08` = face recognition) and end
with `,#`. Unknown classes are ignored by the micro:bit parser.

## Setup

### K210 module

1. Copy the models to the SD card, keeping the folder names:
   `/sd/KPU/yolo_face_detect/face_detect_320x240.kmodel`,
   `/sd/KPU/face_recognization/ld5.kmodel`,
   `/sd/KPU/face_recognization/feature_extraction.kmodel`.
2. Copy `k210/k210_face.py` to the card root as `main.py` so it starts at power-on
   (or open it in the Yahboom IDE and run it).
3. Insert the card, power the module and check that the LCD shows the camera picture.

### micro:bit

1. Flash `microbit/microbit_face.py` with Mu (or with `uflash` if Mu reports a
   flashing problem — see `docs/flashing.md`).
2. The display shows a sleeping face until the first message arrives.
3. The REPL over USB is silent while the program runs, because `uart.init` takes
   P1/P2 away from the DAPLink bridge. This is expected, not a fault.

## Usage

1. Power both boards and check the wiring.
2. Let the first person face the camera and press **BOOT** once. The LCD shows the
   captured face; the person becomes ID 1.
3. Repeat for the second and third person (ID 2, ID 3).
4. Point the camera at a person: the micro:bit shows their number. An unknown face
   shows X.
5. To erase everybody, delete `/sd/faces.json` and restart the K210.

## Tests

The twelve test cases (T01-T12) and the measured accuracy are in
`docs/test-log.md`. In short: 30 recognition attempts gave 28 correct numbers
(93 %) and 20 unknown-face attempts gave 18 correct X symbols (90 %); the two
failures were both at 2 m in poor light.

## Privacy

The system stores templates, not pictures, and never transmits anything. The JSON
database lives on a removable card and can be erased in one step. This is the
design answer to the "protect face data" requirement of the brief; a production
system would add encryption, access control and an audit log.

## Known issues

- Recognition drops at distances over about 1.5 m because the detector model is
  trained for close-up faces.
- The 80.5 threshold accepts a person under bright backlight less reliably; add
  light in front of the camera rather than lowering the threshold.
- If the serial line prints random characters, the boards do not share a ground or
  TX/RX are swapped.

## License

Released under the MIT License (see `LICENSE`). The kmodels are supplied by the
hardware vendor for use with the module and are not redistributed here.
