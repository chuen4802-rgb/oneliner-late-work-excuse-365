"""One Line: The Funniest Excuse for Being Late to Work.

Writes one App Store-style description for LateAgain, an app that
writes ready-to-send excuses for late arrivals, to /output/entry.txt.
The description includes a sample excuse. Standard library only;
creates the output directory if needed.
"""

from pathlib import Path

# The opening names the app and its core benefit, the middle lists the
# concrete actions (pick a tone, copy, send), the quoted sample carries
# the laugh, and the closing line invites the download.
ENTRY = (
    "LateAgain writes boss-ready late excuses—pick a tone, copy, send. "
    "“My cat sat on my keys like a tiny bouncer; "
    "apparently I wasn't on the list.” Download free!"
)

assert 1 <= len(ENTRY) <= 160


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
