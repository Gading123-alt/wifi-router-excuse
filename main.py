"""One-line excuse in the router's own voice: its captive portal."""

import os

MAX_CHARS = 200  # gate in RULES.txt: 1 to 200 characters

LINE = (
    "At 8:13 I dropped your call to show my captive portal, demanded "
    "the password I invented in 2019, forgot it myself, and now we're "
    "both locked out; I'm just the one blinking about it."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
