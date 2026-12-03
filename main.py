#!/usr/bin/env python3
"""Entry for make.fun bounty u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.

Writes exactly one word to /output/entry.txt.

The word is "sonder": the realisation that each random passerby is living a
life as vivid and complex as your own. Chosen after a 10-candidate pairwise
duel (see BRIEF.md section E / CANDIDATES.md): it lands in one breath, carries
beauty and existential power, is fresh rather than the obvious first word, and
stands alone with no explanation or context.
"""

import os

WORD = "sonder"  # one word, no trailing newline: the gate counts 1-280 chars.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
