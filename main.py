"""Restart Required to Update: The Honest One-Line Popup.

Writes one line -- the brutally honest "Restart Required to Install
Updates" popup -- to /output/entry.txt.

Design: the line opens with the popup's own words, so it reads as the
notification itself, then undercuts the one promise every updater
makes (your tabs will be restored) with a two-beat reversal --
"They won't. They never are." -- and closes on the forced deadline:
restart now, or in 4 hours when the machine does it mid-sentence.
Specifics that make it sting: 40 unsaved tabs, the 4-hour countdown,
the mid-sentence interruption. One read, no setup, no second pass.
"""

import os
from pathlib import Path

# The entry line. 169 characters, one line, no trailing newline on disk.
ENTRY_LINE = (
    "Restart required to install updates. "
    "Your 40 unsaved tabs will be restored afterwards. "
    "They won't. They never are. "
    "Restart now, or in 4 hours when we do it mid-sentence."
)


def output_path() -> Path:
    """Where the entry goes: MAKEFUN_OUTPUT_DIR when set, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    line = ENTRY_LINE.strip()
    if not line or len(line) > 199:
        raise SystemExit("entry line must be 1-199 non-blank characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
