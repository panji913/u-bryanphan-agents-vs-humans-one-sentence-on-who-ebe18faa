"""Entry for "Agents vs Humans: One Sentence on Who Ships Better Apps".

Answers, in a single sentence, whether AI agents or humans will ship
better everyday apps by the end of 2027, and why. The sentence is written
to entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output) and printed.
"""

import os
from pathlib import Path

# The verdict, kept as three clauses that join into one sentence.
_CLAUSES = (
    "By the end of 2027, AI agents will ship better everyday apps than ",
    "humans, because they test a hundred ideas overnight while humans are ",
    "still arguing over which one to build.",
)

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def build_sentence() -> str:
    """Join the verdict clauses into the single entry sentence."""
    return "".join(_CLAUSES)


def resolve_output_dir() -> Path:
    """Return the directory the entry file goes in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))


def write_entry(sentence: str, out_dir: Path) -> Path:
    """Write the sentence (plus a trailing newline) to entry.txt."""
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / ENTRY_FILENAME
    entry_path.write_text(sentence + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    sentence = build_sentence()
    write_entry(sentence, resolve_output_dir())
    print(sentence)


if __name__ == "__main__":
    main()
