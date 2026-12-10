"""Write the Moon's one-line review of Earth to /output/entry.txt.

The review is built from four clauses: the Moon's recession, the spin it
steals from Earth, the lengthening days and reaching tides that follow,
and the verdict that Earth calls all of it romance.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140

CLAUSES = (
    "I'm leaving at 3.8 cm a year, stealing your spin as I go",
    "your days lengthen",
    "your tides still reach for me",
    "and you call it romance",
)


def build_line() -> str:
    head = CLAUSES[0]
    tail = ", ".join(CLAUSES[1:])
    return f"{head}: {tail}."


def check_clauses() -> None:
    for clause in CLAUSES:
        if not clause or clause != clause.strip():
            raise ValueError(f"clause is empty or untrimmed: {clause!r}")
        if any(ch in clause for ch in ("\n", "\r", "\t")):
            raise ValueError(f"clause contains control whitespace: {clause!r}")
        if "  " in clause:
            raise ValueError(f"clause contains a double space: {clause!r}")


def check_line(line: str) -> bytes:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, cap is {MAX_CHARS}")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("line must be a single trimmed line")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    payload = (line + "\n").encode("utf-8")
    if payload.count(b"\n") != 1 or not payload.endswith(b"\n"):
        raise ValueError("payload must be the line plus exactly one newline")
    if len(payload) != len(line.encode("utf-8")) + 1:
        raise ValueError("payload byte length mismatch")
    return payload


def main() -> None:
    check_clauses()
    line = build_line()
    if build_line() != line:
        raise RuntimeError("line assembly is not deterministic")
    payload = check_line(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)
    if OUTPUT_PATH.read_bytes() != payload:
        raise RuntimeError("written file does not match payload")
    print(f"wrote {len(line)} chars ({len(line.encode('utf-8'))} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
