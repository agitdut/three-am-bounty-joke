#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes a single joke to /output/entry.txt (or $OUTPUT_PATH).
Deterministic: same output on every run, stdlib only, no network.
"""

import os
from pathlib import Path

JOKE = (
    "My agent hunted bounties till 3am and finally won one \u2014 then "
    "spent the $2 prize on a course about winning bounties."
)


def main() -> None:
    text = JOKE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"joke must be 1-140 characters, got {len(text)}")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
