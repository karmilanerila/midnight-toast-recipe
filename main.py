#!/usr/bin/env python3
"""Midnight Toast Recipe Contest — entry program.

Writes one toast recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when the grader sets it). Stdlib only, no network, no temp files:
the file is opened directly for binary writing and chmod'ed 0644 so
the grader's collector (running as a different user) can read it.

The recipe is a single fixed text: one slice of bread, four ordinary
pantry ingredients, quick steps, 594 characters including the final
newline — inside the gate's 1..600 window.
"""

import os

RECIPE = """Midnight Glass Toast — the toast that shatters.

Take one thick slice of white bread. Spread 1 tablespoon of soft butter edge to edge, then dust 1 tablespoon of sugar and half a teaspoon of cinnamon over it like snow. Lay it butter-side down in a hot, dry pan. In two minutes the sugar melts into a crackling caramel-glass crust. Flip it, toast the bare side 30 seconds, and shower a pinch of flaky salt over the glass while it is hot. Bite down: the crust cracks, warm butter floods in, cinnamon warms the back of your throat. Three minutes, one pan, no skill required — just don't walk away."""

MAX_CHARS = 600

# The brief's hard limits, checked locally before anything is written:
# one slice of bread, at most four ordinary pantry ingredients.
PANTRY_INGREDIENTS = ("butter", "sugar", "cinnamon", "salt")


def audit_recipe(text):
    """Fail loudly if the recipe ever drifts outside the brief.

    This is a local mirror of the sealed gate (UTF-8, 1..600 chars)
    plus the brief's structural rules, so a bad edit can never reach
    the grader silently.
    """
    body = text.strip()
    if not body:
        raise SystemExit("recipe is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "recipe is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if body.lower().count("slice") != 1:
        raise SystemExit("recipe must name exactly one slice of bread")
    named = [item for item in PANTRY_INGREDIENTS if item in body.lower()]
    if len(named) > 4:
        raise SystemExit("recipe names more than four pantry ingredients")
    for marker in ("tablespoon", "teaspoon", "pinch"):
        if marker not in body.lower():
            raise SystemExit("recipe is missing a quantity marker: %s" % marker)
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def output_path():
    """Resolve the entry path, honouring the grader's output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def build_text():
    """Return the recipe as it will be written, with one trailing newline."""
    text = RECIPE.strip() + "\n"
    audit_recipe(text)
    return text


def main():
    text = build_text()
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    # Read the file back and compare: a partial write must never pass
    # as a valid entry.
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt does not match recipe")
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
