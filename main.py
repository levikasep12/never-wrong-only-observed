#!/usr/bin/env python3
"""Quantum One-Liner Sprint -- entry.

The bounty wants one funny line, at most 280
characters: something a quantum computer would say,
or a joke about quantum physics, superposition,
entanglement or Schrodinger's cat. The judge brief
weighs wit first -- a turn of thought, not a pun
bolted onto jargon -- then originality, then a voice
that sounds like a quantum computer curious about
its own strangeness rather than a lecturer, then
how cleanly the line lands in one go.

This program writes its line to /output/entry.txt,
the path the program/v1 harness reads, after
auditing it: a single non-empty line inside the
280-character cap. The line is a fixed literal, so
every run writes identical bytes. Standard library
only, no network, and the local fallback path
resolves from this file's own directory, never
from the working directory.
"""

import os
from pathlib import Path

# First draft: lean on superposition as a refusal to
# commit -- finished and not started at once. It is
# on topic and the voice is right, but superposition
# jokes about not choosing are the first gag every
# entrant reaches for, and the brief explicitly
# rewards the idea the judge has not met before.
# "Will not be rushed" also ends on attitude instead
# of a turn: the line states its strangeness rather
# than cashing it in.
#
# Revision: move from superposition to measurement,
# where the strangeness has a consequence. Before
# anyone looks, every answer the machine holds is
# genuinely true at once; the act of checking is
# what forces one answer to stand and the rest to
# fall. So the machine's defence writes itself: it
# has never once been wrong, it has only ever been
# observed. The turn is the last two words swapping
# the charge (wrong) for the physics (observed),
# and the voice stays a quantum computer musing on
# its own oddness, not a lecture about it.
LINE = (
    "I keep every answer true at once until you look, "
    "so I have never been wrong, only observed."
)

MAX_CHARS = 280


def output_path() -> Path:
    """Return where the judged text must be written.

    Under the harness, /output is mounted and writable.
    Run by hand there is no such mount, so the text goes
    to an output folder beside this script instead.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_line(text: str) -> None:
    """Refuse any text the gate or the brief would refuse."""
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, cap is {MAX_CHARS}"
        )
    # The brief wants one line that lands in one go:
    # a second sentence means the joke needed help.
    for mark in (". ", "! ", "? "):
        if mark in text:
            raise SystemExit(
                "entry text must be a single sentence"
            )


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
