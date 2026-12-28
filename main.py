"""Monday Ate My Alarm: one funny excuse line, 160 characters or fewer.

Writes exactly one line to /output/entry.txt as the competition requires.
Falls back to ./entry.txt when /output is not writable (local testing).
"""

import os

EXCUSE = (
    "Sorry I'm late — my alarm clock unionized overnight, "
    "demanded weekends off, and is now picketing my pillow."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
