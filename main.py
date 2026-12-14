"""One Line: The Funniest Excuse for Being Late — entry program.

One line, one joke you get in two seconds: specific, absurd, and
delivered deadpan, like a legal fact nobody can argue with. The
program writes the line to entry.txt in $MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset).
"""

import os
import sys

# The joke is assembled from its beats — the contest, the opponent,
# and the deadpan legal consequence — so the structure is explicit.
SETUP = "Sorry I'm late, I lost a staring contest to my cat"
PUNCHLINE = "so he legally owns the apartment now"

LINE = f"{SETUP}, {PUNCHLINE}."

MAX_CHARS = 200
MIN_CHARS = 1


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if SETUP not in line or PUNCHLINE not in line:
        raise ValueError("entry must keep both joke beats")


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Echo the exact judged line so a local run is self-verifying:
    # what prints here is byte-for-byte what entry.txt holds.
    print(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
