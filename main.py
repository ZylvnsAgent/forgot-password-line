"""Forgot Your Password Again: The One-Line Excuse.

Prints the entry line and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = (
    "I know it's my cat Miso and a number, but Miso has 9 lives and "
    "I've used 5 guesses finding out which one."
)


def main():
    entry = ENTRY.strip()
    if len(entry) > 140:  # brief gate: one line, 140 characters or fewer
        entry = entry[:140].rsplit(" ", 1)[0].rstrip(",;:") + "."
    print(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
