#!/usr/bin/env python3
"""The One Percent Excuse - one-liner entry for make.fun.

The line is the excuse a laptop gives as it dies at one percent
battery. The laptop does not apologise: it blames the user. Forty-seven
open tabs and a video rendering, and the human has the nerve to act
surprised that the battery gave out. The dying line, "Tell the charger
I loved it", is the joke's payoff: the laptop treats the charger like
a lost love, which is exactly how a laptop that lived on the edge
would go out — dramatic, loyal, and entirely the user's fault.

Writes the single line (under the 199 limit) to /output/entry.txt,
where the judge reads it.
"""
import os

LINE = "Don't blame me — you had 47 tabs open and a video rendering. I did my best. Tell the charger I loved it."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm the line fits the 199-char gate before the judge sees it.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
