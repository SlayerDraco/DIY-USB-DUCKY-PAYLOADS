"""
RP2040-Zero USB Rubber Ducky code.py
Main execution script - types the payload from payload.dd
"""

import time
from duckyinpython import parse_dd_file

def main():
    # Print payload being executed
    print("Executing payload...")
    
    # Parse and execute the DuckyScript file
    with open('payload.dd', 'r') as f:
        duckyscript = f.read()
    
    # Convert to HID keystrokes
    keystrokes = parse_dd_file(duckyscript)
    
    # Execute each keystroke sequence
    for keystroke in keystrokes:
        print(f"Typing: {keystroke}")
        
        # Type the keystroke sequence
        for char in keystroke:
            # Small delay between characters for realism
            time.sleep_ms(50)
            if char == '\n':
                # Enter key requires a longer press
                time.sleep_ms(200)
            else:
                # Regular key press duration
                time.sleep_ms(100)
        
        # Slight pause between command blocks
        time.sleep_ms(500)
    
    print("Payload execution complete")

if __name__ == "__main__":
    main()
