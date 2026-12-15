"""Friday, 4:58 p.m.  Somebody pressed the button anyway.

Deploying before the weekend turns production into an event nobody
agreed to attend: things jump out, people shout, and the person who
organised it is suddenly very hard to reach.  The status update
below keeps that energy, and the checks keep it honest.
"""

from collections.abc import Iterable
from pathlib import Path

STATUS_UPDATE = (
    "Friday deploy done: production is now a surprise party "
    "nobody RSVP'd to."
)
CEILING = 140
ENTRY_PATH = Path("/output") / "entry.txt"


def _require(condition: bool, complaint: str) -> None:
    if not condition:
        raise AssertionError(complaint)


def vet_the_update(update: str) -> None:
    """Refuse to ship a status update that has lost its nerve."""
    _require(bool(update.strip()), "an empty update fools nobody")
    _require("\n" not in update and "\r" not in update, "one line, like the deploy window")
    _require(
        len(update) <= CEILING,
        f"{len(update)} characters; the ceiling is {CEILING}",
    )
    _require(update.startswith("Friday deploy done:"), "lead with the confession")
    _require("production is now a surprise party" in update, "name the venue")
    _require(update.endswith("nobody RSVP'd to."), "end on the empty guest list")
    _require(update.count(":") == 1, "one colon, one moment of regret")
    _require("!" not in update, "nobody at this party is celebrating")


def _words(update: str) -> Iterable[str]:
    return update.replace(":", " ").replace(".", " ").split()


def ship_it(update: str) -> None:
    """Write the vetted update where the contest expects to find it."""
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_bytes(update.encode("utf-8"))


def run() -> None:
    vet_the_update(STATUS_UPDATE)
    # A deploy this short should also read in one breath.
    _require(len(list(_words(STATUS_UPDATE))) <= 16, "too many words for a Friday")
    ship_it(STATUS_UPDATE)
    print(STATUS_UPDATE)


if __name__ == "__main__":
    run()
