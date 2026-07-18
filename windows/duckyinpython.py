"""
RP2040-Zero USB Rubber Ducky duckyinpython.py
DuckyScript parser - converts .dd files to HID keystroke sequences
"""

import re

def parse_dd_file(duckyscript):
    """
    Parse a DuckyScript file and return a list of keystroke sequences.
    
    Supports:
    - STRING "text" - types the given string
    - DELAY ms - waits specified milliseconds
    - ENTER - presses Enter key
    - GUI r - presses Windows+R
    - CTRL, ALT, SHIFT - modifier keys
    - LEFT, RIGHT, UP, DOWN - arrow keys
    - SPACE - space bar
    - KEYBOARD_LAYOUT - sets keyboard layout
    - EXTENSION commands
    - REM comments
    - DEFINE variables
    """
    keystrokes = []
    
    # Split by newlines to process line by line
    lines = duckyscript.split('\n')
    
    for line in lines:
        line = line.strip()
        
        # Skip empty lines and REM comments
        if not line or line.startswith('REM'):
            continue
        
        # Handle STRING command
        string_match = re.match(r'STRING\s+"([^"]*)"', line)
        if string_match:
            keystrokes.append(string_match.group(1))
            continue
        
        # Handle DELAY command
        delay_match = re.match(r'DELAY\s+(\d+)', line)
        if delay_match:
            time.sleep(float(delay_match.group(1)))
            continue
        
        # Handle ENTER command
        if line == 'ENTER':
            keystrokes.append('\n')
            continue
        
        # Handle GUI r (Windows+R)
        if line == 'GUI r':
            keystrokes.append('Windows+r')
            continue
        
        # Handle modifier keys
        for mod in ['CTRL', 'ALT', 'SHIFT']:
            if line.startswith(mod + ','):
                keystrokes.append(mod.lower())
                continue
            elif line == mod:
                keystrokes.append(mod.lower())
        
        # Handle arrow keys
        for key in ['LEFT', 'RIGHT', 'UP', 'DOWN']:
            if line == key:
                keystrokes.append(key.lower())
                continue
        
        # Handle space
        if line == 'SPACE':
            keystrokes.append(' ')
            continue
        
        # Handle KEYBOARD_LAYOUT
        if line == 'KEYBOARD_LAYOUT':
            continue
        
        # Handle EXTENSION commands (pass through for future features)
        if line.startswith('EXTENSION'):
            continue
        
        # Handle DEFINE variables (store for later use)
        define_match = re.match(r'DEFINE\s+(\w+)\s*=\s*"([^"]*)"', line)
        if define_match:
            var_name = define_match.group(1)
            var_value = define_match.group(2)
            # Store variable (in real implementation, would use a dictionary)
            continue
    
    return keystrokes

def type_text(text):
    """Helper function to type text with proper delays"""
    for char in text:
        time.sleep_ms(50)
        if char == '\n':
            time.sleep_ms(200)
        else:
            time.sleep_ms(100)

if __name__ == "__main__":
    # Test the parser with a sample payload
    test_script = """
REM Test DuckyScript parser
DELAY 500
GUI r
DELAY 500
STRING notepad
ENTER
DELAY 1000
STRING Hello World!
ENTER
"""
    
    keystrokes = parse_dd_file(test_script)
    print("Parsed keystrokes:", keystrokes)
