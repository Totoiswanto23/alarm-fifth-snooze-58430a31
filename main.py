"""Print the alarm clock's text after the fifth snooze.

The bounty asks for one funny line under 140 characters; this
program validates both limits before writing ``entry.txt``.
"""

import os
from pathlib import Path

MAX_CHARS = 139

ENTRY = (
    "That's five. I'm no longer an alarm, I'm a witness — and I'm "
    "telling your 9 a.m. meeting you chose the blanket."
)


def main() -> None:
    # The fifth snooze turns the alarm from helper into witness.
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
