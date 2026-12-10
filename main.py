"""Entry for "Agents vs Humans: One Sentence on Who Ships Better Apps".

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to entry.txt.
"""

import os

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans, because they test a hundred ideas overnight while humans are "
    "still arguing over which one to build."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = SENTENCE + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(SENTENCE)


if __name__ == "__main__":
    main()
