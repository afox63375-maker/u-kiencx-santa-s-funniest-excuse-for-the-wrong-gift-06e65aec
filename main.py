"""Santa's excuse for the wrong gift.

Writes one funny line, in Santa's own cheerful and flustered voice, to
entry.txt inside the output directory. The output directory comes from
the MAKEFUN_OUTPUT_DIR environment variable when it is set, and falls
back to /output otherwise. The line is a fixed constant, so every run
produces byte-identical output.
"""

import os
from pathlib import Path

# The entry itself: one line, Santa apologising from the sleigh.
LINE = (
    "Ho ho ho, sorry, kiddo — Blitzen ate the gift labels, so Grandpa "
    "is rocking your drum kit and you've got his spare dentures."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
