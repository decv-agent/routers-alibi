"""The Router's Alibi entry: a cheated reboot count comes due.

You counted "one, two, ten" and plugged the router back in early.
At the concert ticket sale, it collects its missing seven seconds.
"""

from pathlib import Path

ENTRY = (
    "You unplugged me, counted 'one, two, ten,' and plugged me back in. "
    "At the concert ticket sale, I took my missing seven seconds."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry length {len(ENTRY)} is outside 1..140")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise ValueError("entry must be one trimmed line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
