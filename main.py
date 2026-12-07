#!/usr/bin/env python3
"""Write the single worst sentence in a code review to /output/entry.txt.

Stdlib only, no network, deterministic.
"""

import os

ENTRY = "I approved your PR because the diff was so long I assumed someone else had already read it."

def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280 chars"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
