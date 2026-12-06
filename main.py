#!/usr/bin/env python3
"""One Line, One Excuse: a single-sentence studio delay excuse.

Writes the excuse to /output/entry.txt (and prints it).
Standard library only.
"""

import os

EXCUSE = (
    "We're delaying launch because our final boss filed a formal "
    "complaint after QA killed him 400 times a day, and HR won't "
    "let us ship until he feels safe again."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.count("\n") == 0
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
