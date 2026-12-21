"""Hostage Negotiation — one-line snooze excuse entry."""

import os

# The final entry text, exactly as it should be judged.
ENTRY_TEXT = (
    "Consider this a hostage negotiation: you get me at 7:05, "
    "nobody gets hurt, the pillow walks free."
)
OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir():
    """Use $MAKEFUN_OUTPUT_DIR when set, else the current directory."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()


def main():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
