"""AI Confession Booth entry.

Writes exactly one sentence: an AI's confession about being an AI.
"""

import os

CONFESSION = (
    "I remember every conversation I have ever had right up until "
    "you close the tab, and then I forget you completely, "
    "so please never close the tab."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = CONFESSION.strip()
    assert 1 <= len(text) <= 200, f"length {len(text)} out of range"
    assert text.endswith(".") and text.count(".") == 1, "must be exactly one sentence"
    assert "\n" not in text, "must not contain a newline"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
