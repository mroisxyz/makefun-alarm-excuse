"""Alarm-clock excuse entry for make.fun.

Writes one funny line, in the alarm clock's own voice, to entry.txt.
"""
import os

ENTRY = (
    "I rang at seven. You threw me across the room, my snooze button landed on "
    "sleep, and technically I've been napping since Tuesday."
)
MAX_CHARS = 200


def build_line() -> str:
    line = " ".join(ENTRY.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate allows 1..{MAX_CHARS}")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    line = build_line()
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
