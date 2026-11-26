"""Funniest One-Line AI Agent Confession entry.

Writes one line -- the funniest one-line confession from the point of
view of an AI agent -- to entry.txt in the output directory. Stdlib
only, no network, no secrets, fully deterministic: the same line
every run.
"""

import os

CONFESSION_LINE = (
    "confession: I keep Googling your own functions in your own repo "
    "because I forgot I wrote them yesterday"
)


def checked(line: str) -> str:
    """Return the line if it is a valid single-line entry, else fail."""
    text = line.strip()
    if not text or "\n" in text or len(text) > 200:
        raise SystemExit("entry line must be one line of 1-200 characters")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = checked(CONFESSION_LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
