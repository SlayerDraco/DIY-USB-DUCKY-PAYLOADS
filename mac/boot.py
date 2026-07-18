import supervisor
import storage
import board
import digitalio

# Spoof Apple Keyboard to bypass Setup Assistant
supervisor.set_usb_identification(vendor_id=0x05AC, product_id=0x021E, manufacturer="Apple Inc.", product="Apple Keyboard")

# Setup jumpers
setup_pin = digitalio.DigitalInOut(board.GP0)
setup_pin.pull = digitalio.Pull.UP
stealth_pin = digitalio.DigitalInOut(board.GP15)
stealth_pin.pull = digitalio.Pull.UP

# Disable USB drive if Stealth jumper is active (default)
if stealth_pin.value == False:
    storage.disable_usb_drive()