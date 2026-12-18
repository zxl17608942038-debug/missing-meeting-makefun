"""Missing-meeting excuse entry: one sentence, at most 20 words."""

import os
from pathlib import Path

ENTRY = (
    "I thought 'circle back' meant we'd meet once the circle "
    "finished, but apparently it's still going."
)


def main() -> None:
    """Write the entry line to the output directory the judge reads."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
