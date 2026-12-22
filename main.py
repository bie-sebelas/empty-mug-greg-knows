"""Refill Me, Or Greg Knows.

The empty mug texts Sam at 3:09 PM: empty since 11:42, the ring at
its bottom fossilizing. The refill demand carries a threat, and the
twist lands in the final clause — the mug Sam has been using all
day is Greg's favorite, and Sam stole it.
"""

import os
from pathlib import Path

LINE = (
    "Sam, it's 3:09 PM, I've been empty since 11:42, and that ring "
    "at my bottom is fossilizing. Refill me now, or I tell Greg "
    "you stole his favorite mug."
)


def main() -> None:
    # Bounty cap is 160 characters; keep the text inside it with room
    # to spare, one line, no padding the judge would have to trim.
    assert 120 <= len(LINE) <= 160, len(LINE)
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert "3:09 PM" in LINE, "the 3 PM text needs its exact time"
    # Guard the joke's load-bearing beats so a future edit cannot
    # quietly drop the neglect detail or the Greg twist: the mug has
    # been empty since 11:42, and the threat is that Sam stole Greg's
    # favorite mug.
    assert "empty since 11:42" in LINE, "keep the empty-since detail"
    assert "tell Greg" in LINE, "keep the threat to tell Greg"
    assert "stole his favorite mug" in LINE, "keep the favorite-mug twist"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
