#!/usr/bin/env python3
"""Write the router's one-line excuse to /output/entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "I didn't drop you, I left: 47 devices moved in, the printer started "
    "gossiping, and the neighbour's microwave kept texting me at 2.4GHz "
    "\u2014 even routers know a toxic house."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    except OSError:
        # Local runs may not be able to create /output; stdout still shows it.
        Path("entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
