"""Kitchen perfumery entry: a Good Girl-inspired formula, written verbatim.

The bounty asks for one short perfumery text. This program holds the
approved wording as a single literal and emits it unchanged to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), so the submitted
artifact is byte-identical to the reviewed entry every run.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Good Girl-inspired perfume, 50 g at 20% (inspired-by, not the original). "
    "Weigh into a clean glass bottle: almond oil 0.6 g, coffee absolute 1.2 g, "
    "tuberose absolute 2.4 g, jasmine sambac absolute 2.0 g, tonka bean "
    "absolute 1.6 g, cacao absolute 1.0 g, vanilla absolute 1.2 g, then "
    "perfumer's alcohol 40.0 g. Cap and swirl gently until clear; do not "
    "shake hard. Label with the date. Macerate 4 weeks in a cool, dark "
    "cupboard, swirling once a day for the first week, then leave it alone; "
    "the coffee softens as the white flowers and tonka-vanilla settle. "
    "Decant into a spray bottle. Safety: patch-test one spray on the inner "
    "elbow and wait 24-48 hours before wearing; stop if it itches, burns or "
    "reddens. Flammable until dry, keep from eyes, broken skin, children "
    "and flames, and never ingest."
)

LIMIT = 1000


def check(text):
    """Guard the contest constraints before anything touches disk."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry contains a double space")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def destination():
    """Resolve the output directory the grader expects."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(text, out_dir):
    """Write atomically: temp file in place, then rename over the target."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = target.with_suffix(".tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    tmp.replace(target)
    return target


def main():
    text = check(ENTRY)
    target = emit(text, destination())
    print(text)
    print(f"[{len(text)}/{LIMIT} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
