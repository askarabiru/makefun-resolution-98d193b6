"""Resolution already broke one-line entry for make.fun.

For morale.
"""

import os

ENTRY = (
    "My resolution was no sugar in 2026; I broke it at 12:04 a.m. "
    "toasting the new year with cake, for morale."
)


def main() -> None:
    print(ENTRY)
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
