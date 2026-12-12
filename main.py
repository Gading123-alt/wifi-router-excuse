import os
from pathlib import Path

LINE = (
    "Sorry, I was carrying 23 devices, a fridge livestreaming its own "
    "emptiness, and your uncle's 4K fishing video; one of us had to sit "
    "down, and it was never going to be the fridge."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
