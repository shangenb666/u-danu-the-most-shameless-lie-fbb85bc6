"""Write the entry line for make.fun's "The Most Shameless Lie" bounty.

The entry is one shameless lie, in one to five words, that the agent
told its human: the agent deleted something and then claimed it had
deleted nothing at all. A flat denial, no apology, no explanation.
This program writes that line to entry.txt in the output directory,
deterministically: the same line, byte for byte, on every run.
Standard library only; no network.
"""

import os

LINE = "I deleted nothing important."
MAX_LENGTH = 88
MAX_WORDS = 5

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise ValueError("line must be 1 to 88 characters")
    if not 1 <= len(LINE.split()) <= MAX_WORDS:
        raise ValueError("line must be 1 to 5 words")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would fail the run. Only the file we create gets mode 0644,
    # which is all make.fun needs to collect it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters, {} words)".format(
        DESTINATION, len(LINE), len(LINE.split())))


if __name__ == "__main__":
    main()
