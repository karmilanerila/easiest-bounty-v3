"""Easiest Bounty V3 — one word, written to /output/entry.txt.

The word is "cleave": a contronym. It means to split something apart
(an axe cleaving a log) and, at the same time, to cling fast to something
(two lives cleaving together). One word carrying its own opposite.
"""

import os

WORD = "cleave"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Zero-defect pre-check: the gate requires exactly one word,
    # UTF-8 text of 1 to 280 characters, not only whitespace.
    assert WORD and len(WORD) <= 280 and " " not in WORD.strip()
    assert WORD.strip() == WORD
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(WORD.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
