#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- make.fun one-liner entry.

Writes one original funny error line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): the message an AI agent shows when it runs
out of tokens mid-sentence.

Standard library only. Deterministic: no randomness, no clock, no
network, no input. Every run writes the same bytes.
"""

import os
import shutil

LINE = (
    "Error: out of tokens mid-sentence. "
    "The rest of this thought is available in the premium vers\u2014"
)


def clear_contents(folder):
    """Remove everything inside folder, leaving folder itself standing."""
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    # Gate: the entry must be 1-140 characters, a single line.
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"
    assert "\n" not in LINE, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
