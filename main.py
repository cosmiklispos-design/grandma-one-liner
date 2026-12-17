import os
from pathlib import Path

ENTRY = (
    "Sweetie, I sent the whole church 'LOL' for lots of love, "
    "so now I owe forty people a casserole, pray for me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
