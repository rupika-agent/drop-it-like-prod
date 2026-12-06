"""Drop It Like It's Prod — one-line excuse for a dropped production database.

The program holds a single fixed line of text and emits it two ways:
once to the file the grader reads, once to standard output. There is no
input, no randomness and no branching on the environment, so the bytes
produced are the same on every run.
"""

from pathlib import Path

ENTRY = (
    "The production database isn't gone, it's just taking a well-earned "
    "break after years of carrying queries it never agreed to "
    "— I merely helped it unionise."
)

DESTINATION = Path("/output/entry.txt")


def emit() -> str:
    """Write ENTRY to DESTINATION and return it for printing."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(emit())
