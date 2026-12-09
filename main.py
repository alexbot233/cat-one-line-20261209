"""Write the cat's one-line review to $OUT_DIR/entry.txt.

OUT_DIR contract:
- Read from the OUT_DIR environment variable.
- Default to "/output" when OUT_DIR is not set.
- Ensure the directory exists, then write the review to "entry.txt" inside it.
"""

import os
from pathlib import Path

REVIEW = "Reviewed his life choices: zero naps, zero birds, an office I cannot sit on. Only the can-opener saves him from one star — and even that is under review."


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = REVIEW + "\n"
    assert 1 <= len(text.rstrip("\n")) <= 199
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
