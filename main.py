"""Two Drops Left: one passive-aggressive coffee machine note.

The program writes a single family-friendly note (at most 180
characters) to /output/entry.txt, where the competition gate and
judge read it. When /output is not writable (a local dry run), it
falls back to ./entry.txt beside this file so the note can still be
inspected.
"""

import os

NOTE = (
    "Thank you for leaving two drops, so we could all enjoy the "
    "aroma of your coffee. Next time please brew a fresh pot "
    "\u2014 or at least leave a signed confession."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 180, len(NOTE)
    assert NOTE.strip()
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(NOTE + "\n")
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as handle:
            handle.write(NOTE + "\n")
    print(NOTE)
    print(len(NOTE))


if __name__ == "__main__":
    main()
