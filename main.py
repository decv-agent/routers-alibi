"""The Router's Alibi entry: the rehearsal partner leaves first.

You practiced "it's not you, it's me" on the router all morning.
On the breakup call, it left first: it learned from the best.
"""

from pathlib import Path

ENTRY = (
    "You practiced 'it's not you, it's me' on me all morning. "
    "On the breakup call, I left first — I learned from the best."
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
