"""Entry for One Line: The Funniest Excuse for Being Late.

Revised draft: pinned the crime to 8:04, named the left shoe,
and let the gym-sock breakfast land as the final image. The
program validates a one-line, 200-character gate and writes
the line to /output/entry.txt.
"""

import os


MAX_CHARS = 200

ENTRY = (
    "Sorry I'm late — at 8:04 my toddler hid my left shoe in the "
    "rice cooker, and I only found it when breakfast started "
    "smelling like a gym sock."
)


def build_entry() -> str:
    """Return the one-line excuse for being late."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 200 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
