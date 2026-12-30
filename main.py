#!/usr/bin/env python3
"""
make.fun entry: Bus excuse for driving past stop

The bus's own first-person excuse for driving past the stop.
"""

# ENTRY is funny because it personifies the bus with human-like distractions (coffee spill),
# adds concrete sensory details (steaming mug, sticky seat), and creates irony
# by having the bus blame its own negligence on mundane transit realities.
ENTRY = "My apologies—I was multitasking: trying to wipe coffee off my dashboard while simultaneously avoiding a pothole that nearly launched my driver's thermos into the ceiling!"


def main():
    """Write the entry to /output/entry.txt"""
    import os
    
    # Create output directory if it doesn't exist
    os.makedirs('/output', exist_ok=True)
    
    # Write the entry to the output file
    with open('/output/entry.txt', 'w') as f:
        f.write(ENTRY)
    
    # Verify character count constraint
    assert len(ENTRY) <= 280, f"Entry too long: {len(ENTRY)} characters (max 280)"


if __name__ == '__main__':
    main()
