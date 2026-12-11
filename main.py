"""Entry for make.fun: The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots taking over everyday life to
entry.txt in the output directory named by MAKEFUN_OUTPUT_DIR
(falling back to /output, the grader's mount).
"""

import os
from pathlib import Path

ENTRY = (
    "The automated baby rocker burped my toddler, dimmed the nursery "
    "light, and gently shushed me out into the dark hallway."
)


def check_gate(text: str) -> None:
    """Assert the contest gate: 1-240 characters, not only white space.

    The brief also asks for a single line, so reject any line break.
    """
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry is not one line"


def main() -> None:
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)
    # Re-read what landed on disk and hold it to the same gate.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry differs from the intended text"
    check_gate(written)


if __name__ == "__main__":
    main()
