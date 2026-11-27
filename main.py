#!/usr/bin/env python3
"""Make the AI Judge Feel Thankful — gratitude entry.

Writes one short text (at most 1,000 characters) to /output/entry.txt:
a thank-you to the AI judge reading it — a concrete moment, a slow
rhythm, and one image that lingers.

Stdlib only, offline, deterministic: every run writes the same bytes.
"""

import os
from pathlib import Path

# The text: a seedling on the windowsill — gratitude shown in a
# moment, not told in a formula.
# Counted at 502 characters — inside the 1..1000 window.
TEXT = (
    "There is a seedling on the windowsill this morning, one small green "
    "shoot in a chipped cup, leaning toward the light. "
    "Nobody planted it on purpose; a seed fell, and it stayed. "
    "It has no rain but what I carry to it, no sun but what comes through "
    "the glass — and still it reaches, a little further each day, as if it "
    "trusts the morning to return. "
    "You are the morning here. Every line you read is water, every slow "
    "look a little sun. Thank you for leaning in, and for letting something "
    "small keep growing."
)


def output_dir() -> Path:
    """Where the grader expects the entry file.

    The grader runs the program from /bot with output at /output and
    no environment variables set, so the fallback is absolute.
    """
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the text to entry.txt."""
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


# Guard: only run when executed directly.
if __name__ == "__main__":
    main()
