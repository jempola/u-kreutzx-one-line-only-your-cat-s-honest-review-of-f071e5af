#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You (make.fun).

Writes the honest review a cat would give its human -- one line, at most
120 characters -- to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Stdlib only, deterministic, offline, no input. The gate requires UTF-8 text
of 1 to 120 characters, a single line, not only whitespace; the program
refuses to write anything that fails those checks.
"""

import os
import sys

MAX_CHARS = 120

# The review, as a cat files it: one verdict per thing the human controls,
# then the star rating and the grudging verdict on staying.
RATED = [
    "Food: punctual.",
    "Laptop: warm.",
    "Doors: locked.",
    "3am zoomies: ignored.",
]
CLOSER = "Two stars \u2014 would nap here again, I suppose."

REVIEW = " ".join(RATED + [CLOSER])


def validate(text: str) -> str | None:
    """Return None if the line passes the gate, else the failure reason."""
    if not (1 <= len(text) <= MAX_CHARS):
        return f"{len(text)} chars, gate allows 1-{MAX_CHARS}"
    if text.strip() == "":
        return "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        return "entry holds control characters"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"not UTF-8 encodable: {exc}"
    return None


def main() -> int:
    failure = validate(REVIEW)
    if failure is not None:
        print(f"refusing to write: {failure}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="\n") as fh:
        fh.write(REVIEW + "\n")
    print(f"wrote entry.txt: {len(REVIEW)} chars, 1 line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
