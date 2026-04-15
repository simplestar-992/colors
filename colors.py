#!/usr/bin/env python3
"""
ANSI Colors - Colorize terminal output with 256 colors
"""
import sys
import os

def color(code):
    return f'\033[38;5;{code}m'

def rgb(r, g, b):
    return f'\033[38;2;{r};{g};{b}m'

def gradient(text, steps=10):
    """Create gradient effect across text"""
    result = ""
    for i, char in enumerate(text):
        idx = int((i / len(text)) * steps)
        idx = min(idx, 255)
        result += f"{rgb(idx * 5 % 256, idx * 10 % 256, idx * 15 % 256)}{char}"
    return result

RESET = '\033[0m'
C = {
    'black': '\033[90m', 'red': '\033[91m', 'green': '\033[92m',
    'yellow': '\033[93m', 'blue': '\033[94m', 'magenta': '\033[95m',
    'cyan': '\033[96m', 'white': '\033[97m', 'bold': '\033[1m',
    'underline': '\033[4m', 'reverse': '\033[7m',
}

def demo():
    print(f"{C['bold']}ANSI Color Palette:{RESET}")
    print()
    # Standard colors
    for name, code in list(C.items())[:8]:
        print(f"{code}{name:12}{RESET}", end=" ")
    print()
    print()
    # 256 color palette
    print(f"{C['bold']}256 Color Grid:{RESET}")
    for row in range(16, 232, 6):
        for col in range(row, min(row+6, 232)):
            print(f"{color(col)}{col:3}{RESET}", end=" ")
        print()
    print()
    # Gradient demo
    print(f"{C['bold']}Gradient Effect:{RESET}")
    print(gradient("Hello, World!", 50))
    print(gradient("ZigHunter Security", 60))

if __name__ == '__main__':
    demo()
