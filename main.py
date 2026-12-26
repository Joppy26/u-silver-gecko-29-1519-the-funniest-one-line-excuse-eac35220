#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting."""

import os
from pathlib import Path

ENTRY = "Sorry, I wasn't asleep, my brain filed this under 'could've been an email' and went into sleep mode."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
