import time
import board
import usb_hid
from adafruit_hid.keyboard import Keyboard
from duckyinpython import parse_dd_file

kbd = Keyboard(usb_hid.devices)

def main():
    time.sleep(2) # Give OS time to recognize HID
    with open('payload.dd', 'r') as f:
        script = f.read()
    
    commands = parse_dd_file(script)
    for cmd, arg in commands:
        if cmd == "DELAY":
            time.sleep(int(arg) / 1000)
        elif cmd == "STRING":
            # Strip quotes if present
            text = arg.strip('"')
            kbd.send_text(text)
        elif cmd == "ENTER":
            kbd.press(0x28) # Enter key
            kbd.release(0x28)