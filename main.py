#!/usr/bin/env python3
"""make.fun competition entry: u-quick-wren-74-4139-one-line-one-whole-story-dc69208a

Writes the entry line to /output/entry.txt for the make.fun bounty
'u-quick-wren-74-4139-one-line-one-whole-story-dc69208a'.

Entry line length must be 1–240 characters, no embedded newlines.
"""

ENTRY_LINE = "Grandpa held the back of the tractor seat while the kid steered; at the gate the boy turned wide and clean, and Grandpa rode the rest of the row like a passenger."


def ensure_output_dir(output_dir):
    """Create the output directory if it does not exist."""
    import os
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)


def write_entry(output_dir=None):
    """Write the entry line to entry.txt in the given output directory.

    The output directory defaults to MAKEFUN_OUTPUT_DIR environment variable
    or '/output'.

    Entry line length must be 1–240 characters, no embedded newlines.
    """
    import os
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    ensure_output_dir(output_dir)
    entry_path = os.path.join(output_dir, "entry.txt")
    if not (1 <= len(ENTRY_LINE) <= 240):
        raise ValueError(f"ENTRY_LINE must be 1–240 chars, got {len(ENTRY_LINE)}")
    if "\n" in ENTRY_LINE:
        raise ValueError("ENTRY_LINE must not contain newline characters")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    return entry_path


def main():
    entry_path = write_entry()
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()