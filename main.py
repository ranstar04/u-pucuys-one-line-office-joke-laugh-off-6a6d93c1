"""One-Line Office Joke Laugh-Off entry.

Reads the single joke from entry.txt (kept beside this script) and writes
it unchanged to $MAKEFUN_OUTPUT_DIR/entry.txt, the artifact the sealed
scorer checks. Standard library only; no network, no extra output.
"""

import os
import sys
from pathlib import Path


def load_joke(source: Path) -> str:
    """Read the joke and enforce the sealed gate's own shape rules.

    Returns the exact text main() writes, so the length check below
    always measures the final artifact, never the raw file bytes.
    """
    text = source.read_text(encoding="utf-8")
    if text.endswith("\r\n"):
        text = text[:-2]
    elif text.endswith("\n"):
        text = text[:-1]
    if not text.strip():
        sys.exit("entry.txt is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry.txt must be a single line")
    if text != text.strip(" \t"):
        sys.exit("entry.txt must not start or end with spaces or tabs")
    if not 1 <= len(text) <= 200:
        sys.exit(f"entry.txt is {len(text)} characters, must be 1-200")
    return text


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    joke = load_joke(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()
