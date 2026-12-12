"""The router explains itself: one excuse line for the dropped
connection, delivered to the grader's output directory."""

import os

EXCUSE = (
    "I didn't drop you — at 7:03 a.m. I gave your IP address to the "
    "smart fridge because it asked in perfect DHCP, and now it streams "
    "milk expiry dates in 4K while your call buffers."
)


def emit() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    emit()
