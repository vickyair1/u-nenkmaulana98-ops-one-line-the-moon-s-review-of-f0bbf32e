"""Write the Moon's one-line review of Earth to /output/entry.txt.

The review is assembled from three beats: a star verdict, the fixed place
Earth holds in the Moon's sky, and the closing presumption that the Moon
is the one doing the following.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140

VERDICT = "Two stars"
OBSERVATION = "you hang fixed in my sky, gorgeous and ungrateful"
CLOSING = "still sure I follow you"


def build_line() -> str:
    return f"{VERDICT}: {OBSERVATION}, {CLOSING}."


def check_beats() -> None:
    for beat in (VERDICT, OBSERVATION, CLOSING):
        if not beat or beat != beat.strip():
            raise ValueError(f"beat is empty or untrimmed: {beat!r}")
        if any(ch in beat for ch in ("\n", "\r", "\t")):
            raise ValueError(f"beat contains control whitespace: {beat!r}")
        if "  " in beat:
            raise ValueError(f"beat contains a double space: {beat!r}")
        if beat.endswith("."):
            raise ValueError(f"beat must not carry its own full stop: {beat!r}")


def check_line(line: str) -> bytes:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, cap is {MAX_CHARS}")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("line must be a single trimmed line")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must end with exactly one full stop")
    payload = (line + "\n").encode("utf-8")
    if payload.count(b"\n") != 1 or not payload.endswith(b"\n"):
        raise ValueError("payload must be the line plus exactly one newline")
    if len(payload) != len(line.encode("utf-8")) + 1:
        raise ValueError("payload byte length mismatch")
    return payload


def main() -> None:
    check_beats()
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
