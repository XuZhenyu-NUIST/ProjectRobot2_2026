# Flashing the micro:bit when Mu fails

## Symptom

Mu 1.2.0 on Windows shows a popup equivalent to

> There was a problem flashing the micro:bit. Do not disconnect the device until
> flashing is complete.

and the LED matrix does not change. The `MICROBIT` drive still mounts and a text file
can be written to it, so the USB connection and the DAPLink firmware are fine
(DAPLink v0257 in this build).

## Cause

The board had no MicroPython runtime on it. Mu first checks the MicroPython version
over the serial port and only then flashes; on a board with no runtime, that check
cannot succeed and the GUI flash thread raises the error.

## Workaround

Flash the hex file directly with the `uflash` copy that ships inside Mu's own Python:

```powershell
& "...\Mu Editor\Python\python.exe" -c @"
import mu.contrib.uflash as uflash
uflash.flash(python_script=r'C:\path\to\microbit_face.py',
             paths_to_microbits=[r'E:\'])
"@
```

Writing the hex to the drive works too: copy the file to `E:\` and the DAPLink
bootloader consumes it (the `Remount count` in `DETAILS.TXT` increases by one).

## Verify

A small test program that only prints is enough:

```python
from microbit import *
display.show(Image.HEART)
print("PING")
```

Watch the REPL in Mu over COM6: the expected answer is

```
MicroPython v1.15-64-g1e2f0d280 on 2021-06-30; nRF52833
```

`nRF52833` confirms a micro:bit V2, which is what this project uses.

## After flashing the real program the console goes silent

`microbit_face.py` calls `uart.init(tx=pin1, rx=pin2)` and takes P1/P2 away from the
DAPLink serial bridge, so nothing appears in the Mu console any more. This is
expected behaviour, not a fault. Use the LED matrix as the output.

If the board must be flashed again, press the reset button on the back of the board
while holding the flash dialog open, or repeat the `uflash` command above.
