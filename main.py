#!/usr/bin/env python3
"""The late-to-work excuse: print it and save it as the entry."""

from pathlib import Path

ENTRY = (
    "Sorry, a goose blocked the road staring down my bus like it "
    "owned it, and nobody had paperwork to prove otherwise."
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
