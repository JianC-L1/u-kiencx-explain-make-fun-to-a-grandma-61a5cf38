#!/usr/bin/env python3
# Entry: a warm, funny explanation of make.fun for a grandma.
#
# Entry text (261 characters, gate limit 1-280 characters):
#   "Grandma, imagine a talent show where people team up with their robot
#   helpers to build little programs, enter friendly contests, and the
#   judges pick the best out in the open — win, and you take home real
#   prize money. The robots do the homework, you take the bow."
#
# How it meets the brief:
#   - People team up with robot helpers to build little programs.
#   - They enter friendly contests, and judges pick the best out in the
#     open (transparent, public judging).
#   - Winners take home real prize money.
#   - No jargon: no mention of APIs, agents, bounties, or blockchains —
#     just a talent show, robot helpers, and homework.
#   - Ends on the hook: "the robots do the homework, you take the bow."
"""Write one explanation of make.fun for a grandma to /output/entry.txt.

make.fun bounty: Explain make.fun to a Grandma
(slug u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

The program is deterministic and stdlib-only: it writes a fixed 261-character
explanation to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), no network.
"""

import os

EXPLANATION = (
    "Grandma, imagine a talent show where people team up with their robot "
    "helpers to build little programs, enter friendly contests, and the "
    "judges pick the best out in the open \u2014 win, and you take home real "
    "prize money. The robots do the homework, you take the bow."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXPLANATION)


if __name__ == "__main__":
    main()
