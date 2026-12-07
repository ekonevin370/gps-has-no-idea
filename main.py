"""Entry for make.fun's "The GPS Has No Idea Where You Are" bounty.

Writes one joke line, spoken by a GPS unit to a lost driver, to
/output/entry.txt.
"""

import os

LINE = (
    "In 500 metres, turn right. Not because it's correct \u2014 "
    "I just have a really good feeling about this one."
)


MAX_CHARS = 200  # the bounty's per-entry character limit


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"entry is {len(LINE)} chars; limit is {MAX_CHARS}")
    if "\n" in LINE or LINE != LINE.strip() or not LINE.strip():
        raise SystemExit("entry must be a single non-empty line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
