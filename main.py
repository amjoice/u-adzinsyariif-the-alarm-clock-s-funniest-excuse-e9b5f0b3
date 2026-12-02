"""The Alarm Clock's Funniest Excuse entry.

Writes one line (at most 100 characters) to /output/entry.txt: the excuse
an alarm clock gives its owner for failing to wake them up. The clock
confesses it caught the owner's snooze habit like a virus.
"""

import pathlib

EXCUSE = "I snoozed too. Turns out it's contagious, and you've been patient zero for years."


def main() -> None:
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
