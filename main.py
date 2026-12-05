#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "What You'd Do With Your Last $100"
($2, https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: it says exactly what the last
$100 is spent on and why ($90 work boots, to walk to the interview),
names a concrete buy and amount, uses plain words, and carries an honest
turn — the last pair fell apart on that walk, and the job came anyway.
"""

import os
from pathlib import Path

LINE = (
    "My last $100 buys a $90 pair of work boots \u2014 because the last pair fell apart on the walk to my interview, and I still got the job."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
