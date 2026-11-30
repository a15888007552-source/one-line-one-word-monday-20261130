"""One Word Monday — make.fun entry.

Writes a single word that sums up a Monday to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

# The word: Monday is the cold restart after the weekend shutdown —
# the system groans back to life and every tab reopens at once.
WORD = "reboot"


def output_path() -> str:
    """Resolve the entry file path from MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def write_entry(path: str) -> None:
    """Write the word as UTF-8 text, with no trailing newline."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        # newline="" disables newline translation, so no platform can
        # append a trailing newline and break the exactly-one-word gate.
        f.write(WORD)


def main() -> None:
    write_entry(output_path())


if __name__ == "__main__":
    main()
