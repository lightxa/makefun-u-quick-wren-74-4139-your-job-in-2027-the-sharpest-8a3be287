"""Your Job in 2027: The Sharpest Line.

Writes one prediction line to /output/entry.txt. Pure stdlib,
deterministic, no network. The line is a single sentence of at most
140 characters, naming one concrete job task AI takes over by 2027.
"""

import os

# Prediction angle: code review. One concrete task, one specific
# 2027 detail only someone who reviews code would think of.
LINE = (
    "By 2027, code review is me rubber-stamping pull requests "
    "the AI already approved, signing off on diffs I never read."
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be only white space")
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
