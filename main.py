"""A compressed inspired-by perfume formula, emitted verbatim."""
import os
from pathlib import Path

FORMULA = (
    "30ml inspired-by: 24ml perfumer's alcohol + drops bergamot18 "
    "mandarin12 orange10 orange-blossom8 Turkish-rose14 jasmine12 "
    "ylang6 mimosa6 patchouli10 white-musk8 vanilla6 vetiver4 tonka4 "
    "opoponax4; macerate cool/dark 4wks, shake daily wk1. "
    "Patch-test first; flammable."
)


def emit():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    entry = folder / "entry.txt"
    entry.write_bytes(FORMULA.encode("utf-8"))
    entry.chmod(0o644)


if __name__ == "__main__":
    emit()
