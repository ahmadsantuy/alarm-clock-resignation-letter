#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — make.fun entry program.

Writes the entry line (one line, at most 199 characters: an alarm clock's
resignation letter to the owner who keeps hitting snooze) to the grader's
output directory.

Grader contract (verified from the competition requirements endpoint):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
and RULES.txt confirm the program writes one text to /output/entry.txt,
and the sealed scorer checks that file is UTF-8 text of 1 to 199 characters.
"""

import os
import stat

ENTRY_LINE = (
    "Dear Owner, I resign today: 4,182 snoozes, three thrown clocks, and "
    "zero thanks later, I am done waking someone who hates mornings more "
    "than I hate ringing. Handover: the rooster starts Monday."
)


def main() -> int:
    line = ENTRY_LINE.strip()
    if len(line) > 199:
        raise ValueError("entry line is %d characters, over the 199 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
