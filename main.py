"""Two Drops, Full Confession - one note for make.fun."""

import os
from pathlib import Path

LINE = (
    "To whoever left two drops: congratulations, you have invented "
    "homeopathic coffee - please brew a full pot, or sign this one like art."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
