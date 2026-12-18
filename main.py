"""A three-word production outage alert with a parenthetical reason."""

import os
from pathlib import Path

ALERT = "Rollback Rollback Rollback (the first two were confidence-building exercises)"


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ALERT, encoding="utf-8")


if __name__ == "__main__":
    main()
