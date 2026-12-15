"""Real Pain: Deploying on a Friday (140 characters or fewer).

A deploy calendar is really a weekend calendar.  Ship on Friday and
the incident channel becomes your Saturday plans — that is the whole
joke, sized to fit the contest's 140-character cap with room to spare.
"""

import os

LIMIT = 140
DAY = "Friday"
VENUE = "the incident channel"


def compose():
    """Assemble the one-liner from its day, verb, and destination."""
    return f"Deploying on {DAY} is just scheduling your weekend in {VENUE}."


def lint(line):
    """Enforce the cap and keep the calendar metaphor intact."""
    if len(line) > LIMIT:
        raise ValueError(f"{len(line)} chars exceeds the {LIMIT} cap")
    if "\n" in line:
        raise ValueError("one line only")
    for required in (DAY, "weekend", VENUE):
        if required not in line:
            raise ValueError(f"missing '{required}'")
    # No hashtags or emoji padding: the pain should read like a
    # calendar invite, not a social post.
    if "#" in line or not line.isascii():
        raise ValueError("keep it plain text, like an incident title")
    if not line.endswith("."):
        raise ValueError("end with a period, like a closed ticket")
    return line


def ship_it(line):
    """Write the entry where the runner reads it (cwd as fallback)."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


if __name__ == "__main__":
    entry = lint(compose())
    ship_it(entry)
    print(f"{entry} [{len(entry)}/{LIMIT}]")
