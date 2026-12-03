"""The Router's Alibi entry: a humiliated router refuses its own password.

The password begged to be let in, and the guests heard it set. At the
rent-day bank login, the router lets no one in.
"""

from pathlib import Path

ENTRY = (
    "You set my password to 'letmein123' in front of your guests. "
    "At your rent-day bank login, I let no one in."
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
