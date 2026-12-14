"""Late excuse entry: one sentence, written to /output/entry.txt."""

import os
from pathlib import Path

# The toddler, the invisible phone, and a call nobody may hang up on.
LINE = (
    "Sorry I'm late — my neighbour's toddler handed me an invisible phone, "
    "said \"it's for you,\" and hanging up on imaginary Grandma felt illegal."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
