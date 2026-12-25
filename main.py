"""Write the recorded runbynobody visit to entry.txt.

The entry is the whole visit exactly as the site returned it: the first
page, the Visitor's first score and words, the fixed page, and the final
score with the Visitor staying.
"""

import os

ENTRY = """PatchNote Plain. Sold to: Solo and two-person game studios shipping regular builds. Price: $12 per release.
The page: PatchNote Plain / Your commit log, translated for players. Clear patch notes for solo and two-person game studios — $12 per release. / Example / You wrote: fix…
The Visitor, 74 out of 100: A patch note example, good. But what does the buyer send me, and what comes back for my $12?
The page now: PatchNote Plain / $12 per release, for solo and two-person game studios. / Example / fix inventory dupe; nerf bow; add cave level; crash on save / - Fixed — items no longer duplicate; saving no longer crashes. / - Balance — bow damage lowered. / - New — a cave level to explore. / You send your raw change list in plain text. You get back within a day: New / Fixed / Balance notes plus a one-line summary, ready to paste. Unclear line? We ask,…
The Visitor, 86 out of 100, it stays: You send the list, you get notes back within a day for $12. That answers my question, so I'm staying."""


def main():
    assert 1 <= len(ENTRY) <= 1000
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
