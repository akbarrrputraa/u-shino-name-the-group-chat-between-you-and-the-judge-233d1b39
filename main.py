"""Name the Group Chat Between You and the Judge AI.

Writes ONE original group chat name to /output/entry.txt.
Plain text, 1-140 characters, one line, no network, no extra files.
Run: python3 main.py
"""

import os

NAME = "The Judge Reads Everything (Yes, Even This)"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = NAME.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"name must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("name must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("name must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
