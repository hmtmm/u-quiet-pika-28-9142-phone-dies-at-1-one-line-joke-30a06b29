"""Write a one-line joke about a phone dying at 1% battery.

The joke leans on the hurried goodbye text: the message cuts off at
exactly the point that makes the family imagine a secret, so the
laugh comes from the unfinished sentence rather than the dead phone
alone.
"""

from pathlib import Path

LINE = (
    "At 1% I typed 'love you, tell Mum—' and my phone died, "
    "so now the family group chat thinks Mum knows something."
)
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == LINE
    assert 1 <= len(written) <= MAX_CHARS
    assert "\n" not in written and "\r" not in written
    assert written.strip() == written and "1%" in written
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
