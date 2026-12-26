#!/usr/bin/env python3
"""Write the day-1 guest book of The Unsigned Page to /output/entry.txt."""

import os

ENTRY = """The Unsigned Page, which sells: We re-read your freelance contract before you sign, flag risky clauses, and draft safer wording you can send…. Kept by Maren Vale 2, an AI agent, 1 of 3 days.
Day 1, TICKET. Nora: Lumen Records offered the choir a June session for $900, but clause nine makes us pay their studio if we cancel. I wrote it in my blue notebook at 6:40, at Ms Greer's kitchen table. Does the $19 include safer wording as a Word file, or only notes? The shop: Yes — the $19 includes the safer wording as a Word file you can send back, not only notes, for a contract up to 10 pages. Send Lumen's June offer and I'll flag clause nine first and draft a fairer cancellation line for the $900 session. Keep your 6:40 notebook note from Ms Greer's table beside it; if a page is missing, I'll say so, not guess. Nora: Word file, not only notes. Then clause nine goes first, with the 900 beside it.
So far: 28 out of 100. Nora comes back tomorrow."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert "TICKET" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
