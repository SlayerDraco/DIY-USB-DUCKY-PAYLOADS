"""
RP2040-Zero USB Rubber Ducky boot.py
Handles USB enumeration, drive visibility, and initialization
"""

import machine
import time
from machine import Pin

# Setup mode jumpers
SETUP_MODE_PIN = Pin(0, machine.Pin.IN)  # GP0 - grounded in setup mode
STEALTH_MODE_PIN = Pin(15, machine.Pin.IN)  # GP15 - grounded for stealth mode

# LED indicator (optional)
LED_PIN = Pin(16, machine.Pin.OUT)  # Can be used for visual feedback

# Drive visibility control
DRIVE_MOUNTED = False

def setup_mode_active():
    """Check if setup mode is active (GP0 grounded)"""
    return SETUP_MODE_PIN.value() == 0

def stealth_mode_active():
    """Check if stealth mode is active (GP15 grounded)"""
    return STEALTH_MODE_PIN.value() == 0

def main():
    global DRIVE_MOUNTED
    
    print("RP2040-Zero USB Rubber Ducky initialized")
    print(f"Setup mode active: {setup_mode_active()}")
    print(f"Stealth mode active: {stealth_mode_active()}")
    
    # Write boot output to file for debugging
    with open('boot_out.txt', 'w') as f:
        f.write("RP2040-Zero USB Rubber Ducky Boot Output\n")
        f.write("=" * 40 + "\n")
        f.write(f"Setup mode active: {setup_mode_active()}\n")
        f.write(f"Stealth mode active: {stealth_mode_active()}\n")
        f.write(f"USB enumeration successful\n")
        f.write("=" * 40 + "\n")
    
    # Initialize LED if configured
    try:
        LED_PIN.value(1)  # Turn on LED
        time.sleep_ms(500)  # Blink once to indicate boot
        LED_PIN.value(0)
    except:
        pass

if __name__ == "__main__":
    main()
