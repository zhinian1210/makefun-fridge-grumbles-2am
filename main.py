"""Write the fridge's 2 AM grumble to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "It's 2 AM: you don't need cheese, you need closure, and I'm freezing "
    "my shelves off holding the door for your feelings."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
