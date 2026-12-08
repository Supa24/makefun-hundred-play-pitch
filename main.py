"""Minute Lighthouse — make.fun entry for The Hundred-Play Pitch Jam.

Writes a four-line game pitch (Name / Hook / Core loop / Why replay)
to entry.txt in the output directory.
"""

import os

ENTRY_TEXT = """Name: Minute Lighthouse
Hook: Every night you have exactly sixty seconds of lamplight to steer the ships home through a reef that rearranges itself while you sleep.
Core loop: Sweep the beam to reveal rocks, tap to flash warnings at drifting ships, and chain near-misses to feed the flame and keep the light alive.
Why replay: Each dawn deals a new reef, new weather and new ships; saved streaks unlock beam colours and storm nights, and one wreck ends the run — so every night begs one more try.
"""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
