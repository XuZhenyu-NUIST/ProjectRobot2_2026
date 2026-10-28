# Wiring and assembly

## Pins

| K210 pin | Signal | micro:bit pin | Comment |
|---|---|---|---|
| IO8 | UART1 TX (3.3 V) | P2 | result messages from the K210 |
| IO6 | UART1 RX (3.3 V) | P1 | reserved for commands to the K210 |
| GND | ground | GND | required |
| 5 V | power | 3V pin (optional) | normally powered separately |

UART parameters: 115200 baud, 8 data bits, no parity, 1 stop bit. Both boards are
3.3 V, so the pins can be connected directly.

## Power

The K210 module and the micro:bit motor board have separate battery holders in this
build. That is convenient because the micro:bit can be flashed and tested while the
K210 is off, but the two grounds must still be connected, otherwise the serial line
carries random characters.

## Assembly order

1. Fix the two TT motors and the caster to the chassis and screw on the wheels.
2. Mount the battery holder and the motor-driver board; insert the micro:bit.
3. Fix the K210 module to the front plate so that the camera is not blocked by the
   wheels.
4. Connect IO8 to P2, IO6 to P1 and GND to GND with three jumper wires.
5. Insert the microSD card with the model files and `main.py`.
6. Power on and check that the K210 LCD shows the camera picture.
7. Flash the micro:bit program and check that the LED matrix shows the sleeping face.

## Troubleshooting

- **Random characters on the serial line** — no common ground, or TX/RX swapped.
  Swap the two data wires and check the ground first.
- **micro:bit shows nothing** — the K210 has not sent a valid message yet. Watch the
  LCD: if it shows boxes but no ID, the face is not enrolled.
- **K210 screen stays black** — the SD card is missing, the models are in the wrong
  folder, or `main.py` was replaced by the micro:bit program by mistake.
