import time

def parse_dd_file(duckyscript):
    commands = []
    lines = duckyscript.split('\n')
    for line in lines:
        line = line.strip()
        if not line or line.startswith('REM'):
            continue
        # Split command and argument
        parts = line.split(' ', 1)
        cmd = parts[0]
        arg = parts[1] if len(parts) > 1 else ""
        
        commands.append((cmd, arg))
    return commands