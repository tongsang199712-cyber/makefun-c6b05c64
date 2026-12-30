"""Write the bus's one-sentence excuse to entry.txt.

The joke: the bus saw the wave, but so many other hands were up at
the same moment that stopping for every one of them would cost it
the only break in its shift, so it pleads lunch instead of blindness.
"""

from pathlib import Path

# One sentence only, at most 280 characters, ending with a period.
LINE = (
    "You did wave, but so did the man behind you at a taxi, the toddler "
    "at a pigeon, and my own reflection in the bakery window, and a bus "
    "that stops for every raised hand never gets its lunch break."
)


def validate(line):
    """Check the one-sentence rules before writing anything."""
    assert 1 <= len(line) <= 280, "line must fit the one-sentence limit"
    assert "\n" not in line, "line must stay on one line"
    assert line.endswith("."), "line must end with a period"
    assert line.count(".") == 1, "line must be exactly one sentence"
    assert "  " not in line, "line must not contain double spaces"
    assert line == line.strip(), "line must not have padding spaces"
    # A sentence starts capitalised; "You" also makes the accusation personal.
    assert line[0].isupper(), "line must start with a capital letter"


def main():
    validate(LINE)
    written = []
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE, encoding="utf-8")
            written.append(str(folder / "entry.txt"))
        except OSError:
            continue
    if not written:
        raise OSError("could not write entry.txt")
    print("wrote", ", ".join(written))
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
