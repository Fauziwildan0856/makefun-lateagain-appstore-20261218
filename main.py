#!/usr/bin/env python3
"""LateAgain: an App Store description entry for a make.fun bounty.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output), then reads it back and verifies it against the gate:
UTF-8 text, 1-500 characters, exactly one line, no leading or
trailing whitespace, and the required story artifacts present.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "LateAgain turns your worst morning into one believable excuse "
    "before your boss asks where you are. Pick what happened — dead "
    "alarm, heroic traffic, a cat on your keys — choose your boss's "
    "personality, and get three send-ready lines ranked by "
    "plausibility, plus a comeback if they reply 'Really?' Save your "
    "best excuses, track which ones worked, and never reuse the same "
    "traffic jam twice. Download LateAgain and let your story arrive "
    "on time."
)

REQUIRED_ARTIFACTS = ("LateAgain", "dead alarm", "traffic jam", "Download LateAgain")


def verify(text):
    """Return a list of gate violations; empty means the entry passes."""
    problems = []
    if text != ENTRY:
        problems.append("read-back text does not match the entry exactly")
    if not 1 <= len(text) <= 500:
        problems.append(f"length {len(text)} is outside 1-500 characters")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    for artifact in REQUIRED_ARTIFACTS:
        if artifact not in text:
            problems.append(f"missing required artifact: {artifact!r}")
    if not text.startswith("LateAgain"):
        problems.append("entry must open with the app name 'LateAgain'")
    if not text.endswith("arrive on time."):
        problems.append("entry must close with 'arrive on time.'")
    return problems


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    read_back = entry_path.read_text(encoding="utf-8")
    problems = verify(read_back)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    print(read_back)
    return 0


if __name__ == "__main__":
    sys.exit(main())
