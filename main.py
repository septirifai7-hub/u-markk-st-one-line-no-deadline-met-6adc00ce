"""One Line, No Deadline Met — an excuse for a missed deadline.

The bounty asks for one single-line joke, capped at 200 characters,
that excuses a missed deadline: the line and nothing else, no setup,
no second line. The excuse below flips the blame with a straight face —
the deadline ghosted me first, so I am the victim here, not the culprit.
The deadline is late, not me.

Running this program writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when that variable is unset).
"""

import os
from pathlib import Path

ENTRY = "The deadline ghosted me first, so technically I'm the victim here."


def get_entry() -> str:
    """Return the excuse exactly as it should be judged."""
    return ENTRY


def write_entry() -> Path:
    """Write the excuse to entry.txt with no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(get_entry(), encoding="utf-8")
    return target


def main() -> None:
    target = write_entry()
    print(f"Wrote {len(get_entry())} characters to {target}")


if __name__ == "__main__":
    main()
