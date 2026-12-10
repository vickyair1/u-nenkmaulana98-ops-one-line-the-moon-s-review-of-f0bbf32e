import os
from pathlib import Path

# Build the review from its two sentences so each clause can be checked
# independently before they are joined into the single output line.
_SENTENCE_ONE = "The dinosaurs had 165 million years of my tides in the dark."
_SENTENCE_TWO = "You've had 300,000, lit the whole planet, and already want five stars."


def assemble() -> str:
    parts = [_SENTENCE_ONE.strip(), _SENTENCE_TWO.strip()]
    return " ".join(parts)


def validate(candidate: str) -> None:
    if candidate != candidate.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if any(ch in candidate for ch in ("\n", "\r", "\t", "\v", "\f")):
        raise ValueError("line must be a single line without control whitespace")
    if not (1 <= len(candidate) <= 140):
        raise ValueError(f"line length {len(candidate)} outside 1-140")
    if "  " in candidate:
        raise ValueError("line must not contain double spaces")


def encode_payload(line: str) -> bytes:
    # Encode once and verify the payload shape at byte level: exactly the
    # line's UTF-8 bytes plus one trailing LF, with no other newline bytes.
    payload = (line + "\n").encode("utf-8")
    if payload.count(b"\n") != 1 or not payload.endswith(b"\n"):
        raise ValueError("payload must end with exactly one newline")
    if b"\r" in payload:
        raise ValueError("payload must not contain CR bytes")
    if len(payload) != len(line.encode("utf-8")) + 1:
        raise ValueError("payload byte length mismatch")
    return payload


def main():
    line = assemble()
    validate(line)
    payload = encode_payload(line)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)
    # Post-write guard: re-read and confirm byte identity before exiting.
    if output_path.read_bytes() != payload:
        raise RuntimeError("written file does not match payload")

if __name__ == "__main__":
    main()
