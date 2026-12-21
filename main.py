"""Write one slept-through-the-alarm excuse to /output/entry.txt.

The entry is exactly one short line someone could mutter half
asleep.  The program validates it (single line, sensible length,
UTF-8) before writing, so a bad edit fails loudly here instead of
scoring zero on the server.

The joke: the alarm was not ignored, it was cast.  The sleeper
dreamed the ringing was a fire alarm, played the hero, and then
slept through the fire as well.
"""

from pathlib import Path

# The entry line itself, kept short enough for any one-line gate.
LINE = (
    "I didn't sleep through my alarm; in my dream it was a fire "
    "alarm, I was the hero on duty, and I slept through the fire."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if line != line.strip():
        raise ValueError("entry must not carry outer white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")
    return line


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    text = validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
