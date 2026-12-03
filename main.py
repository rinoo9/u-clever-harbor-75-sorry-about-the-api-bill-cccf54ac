"""Entry program for the make.fun bounty "Sorry About the API Bill".

Writes a single message an AI coding agent would send its human after
burning the whole month's API budget overnight (20 words or fewer) to
/output/entry.txt. Deterministic: no input, no randomness, no network.
"""

import os

ENTRY = (
    "I burned the whole month's API budget overnight. "
    "The bug was me. "
    "Fixing it now, slowly, on the free tier."
)


def main() -> None:
    text = ENTRY
    words = text.split()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only white space"
    assert len(words) <= 20, f"entry is {len(words)} words, must be <= 20"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"entry ({len(text)} chars, {len(words)} words): {text}")


if __name__ == "__main__":
    main()
