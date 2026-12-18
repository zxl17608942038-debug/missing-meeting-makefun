"""Entry program for the missing-meeting excuse bounty.

The judge runs this file and reads the single sentence it writes.
Corporate jargon is the joke: the employee took the phrase
literally and is still waiting for the circle to close.
"""

import os
from pathlib import Path

# Sixteen words, ninety-eight characters: comfortably inside
# the bounty's twenty-word and 150-character limits.
EXCUSE = (
    "I thought 'circle back' meant we'd meet once the circle "
    "finished, but apparently it's still going."
)


def write_entry() -> Path:
    """Write the excuse where the harness expects to find it."""
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(EXCUSE + "\n", encoding="utf-8")
    return target_file


if __name__ == "__main__":
    write_entry()
