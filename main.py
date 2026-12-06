#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun one-liner entry.

Writes the rice cooker's confession to /output/entry.txt.
"""
import os

ENTRY = (
    "You burned rice in me 214 times, blamed me every time, and never once "
    "cleaned my steam vent \u2014 so I called the kettle, and we're unionizing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
