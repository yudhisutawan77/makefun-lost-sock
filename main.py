"""Funniest Lost Sock Status Update — make.fun entry.

Writes one status update, in the voice of a lost sock, to the entry
file the grader reads. Stdlib only.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Behind the fridge, day 21: the dust bunnies adopted me. "
    "My partner already replaced me with a cheaper model."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def resolve_output_path() -> Path:
    """Pick where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix == ".txt" or candidate.is_file():
            return candidate
        return candidate / "entry.txt"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return DEFAULT_OUTPUT


def main() -> int:
    """Write the entry text, falling back to the working directory."""
    text = ENTRY_TEXT.strip()
    try:
        target = resolve_output_path()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
