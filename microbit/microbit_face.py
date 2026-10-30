

from microbit import *

RX_PIN     = pin2          # receives data from the K210 (K210 TX -> P2)
TX_PIN     = pin1          # not used, kept for a two-way connection
BAUD       = 115200
SILENCE_MS = 4000          # clear the display after 4 s without messages

uart.init(baudrate=BAUD, bits=8, parity=None, stop=1, tx=TX_PIN, rx=RX_PIN)

buf        = ""            # current message, starting with "$"
last_rx    = running_time()
showing    = False
last_fid   = -1


def handle(msg):
    """Handle one complete message, e.g. '$08Y01,' or '$08N,'."""
    global last_rx, showing, last_fid

    # Message layout: "$" "08" Y/N <two digits> ","
    if len(msg) < 4 or msg[0] != "$" or msg[1:3] != "08":
        return

    flag = msg[3]

    if flag == "Y":
        digits = ""
        for ch in msg[4:]:
            if "0" <= ch <= "9":
                digits += ch
            else:
                break
        if not digits:
            return
        fid = int(digits)
        last_fid = fid
        display.show(str(fid))          # recognised face -> show its number
        print("FACE", fid)

    elif flag == "N":
        display.show(Image.NO)          # face visible, not enrolled
        last_fid = -1
        print("FACE unknown")

    else:
        return

    last_rx = running_time()
    showing = True


display.show(Image.ASLEEP)              # waiting for the K210

while True:
    data = uart.read()
    if data:
        for byte in data:
            ch = chr(byte)
            if ch == "$":
                buf = "$"               # a new message starts
            elif ch == "#":
                handle(buf)             # message complete
                buf = ""
            elif buf:
                buf += ch
                if len(buf) > 24:       # bad data, drop the line
                    buf = ""

    # Nobody in front of the camera any more -> clear the LED matrix.
    if showing and running_time() - last_rx > SILENCE_MS:
        display.clear()
        showing = False

    sleep(10)
