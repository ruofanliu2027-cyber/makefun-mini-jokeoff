"""The One-Sentence Office Joke-Off - a make.fun entry by @liu-ruofan.

The program writes a single one-sentence office joke (at most 199
characters) to /output/entry.txt, where the competition's gate and judge
read it.

The line is assembled from its two beats - the straight office setup
and the surprising turn it lands on - so each half can be sharpened on
its own in later rounds. The joke turns on IT solving the problem too
literally: the replacement needs no maintenance at all, and still
outperforms the person it replaced.
"""

import os
import sys

SETUP = "I asked IT to fix my slow laptop, so they replaced it "
TURN = "with a desk plant \u2014 which somehow still hits more deadlines than I do."
LINE = SETUP + TURN

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def build_line() -> str:
    """Return the office joke, checked against the gate's limits."""
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line must be at most {MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    return line


def main() -> None:
    if "--check" in sys.argv[1:]:
        line = build_line()
        print(f"{len(line)} characters: {line}")
        return
    line = build_line()
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
