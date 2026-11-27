"""One Word for Your Wi-Fi — entry program.

Writes the single entry word to entry.txt in the output directory.
The word describes home Wi-Fi whose signal bars promise a connection
that never actually loads.
"""

import os

_WORD_PARTS = ("li", "ar")
WORD = "".join(_WORD_PARTS)


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
