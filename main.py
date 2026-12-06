#!/usr/bin/env python3
"""The 3AM Bounty Joke — variant C (diversification portfolio).

Writes exactly one line of comedy to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), then a best-effort copy to entry.txt in the
repo root (guarded so a read-only repo never crashes the run).
Deterministic, stdlib only.
"""

import os
import shutil

LINE = (
    "At 3am my agent diversified its portfolio, entering every bounty "
    "on the board \u2014 its only win was $2, spent on coffee it can't drink."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Gate self-check: read back the written file and verify it —
    # 1-140 chars, not only whitespace, and exactly the intended line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 140, f"entry length {len(written)} out of range"
    assert written.strip(), "entry is only whitespace"
    # Best-effort copy to the repo root; must never crash a read-only run.
    try:
        root = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(out_path, os.path.join(root, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
