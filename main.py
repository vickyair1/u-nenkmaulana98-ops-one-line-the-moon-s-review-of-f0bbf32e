"""Emit the Moon's review of Earth as a single line of text.

The harness expects the finished text at /output/entry.txt. The line
pairs the span the Moon spent pulling tides for the dinosaurs with
the much shorter span of the species now asking for its rating.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

# Two clauses, joined once: witnessed deep time, then the verdict.
CLAUSES = (
    "The dinosaurs had 165 million years of my tides in the dark.",
    "You've had 300,000, lit the whole planet, and already want five stars.",
)


def build_line(clauses=CLAUSES):
    """Join the clauses into one line and enforce the entry limits."""
    line = " ".join(clauses)
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must stay on one line"
    assert len(line) <= MAX_CHARS, "entry exceeds 140 characters"
    return line


def write_entry(path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_line() + "\n")


if __name__ == "__main__":
    write_entry()
