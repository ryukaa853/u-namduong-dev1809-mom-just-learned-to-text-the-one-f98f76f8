"""Mom Just Learned to Text: The One-Liner.

Writes the single entry line to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

ENTRY = (
    "GOOGLE HOW DO I UNSEND A TEXT ABOUT DAD'S SURPRISE PARTY SUNDAY... "
    "oh. hi everyone. hi dad. LOVE MOM"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
