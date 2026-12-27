#!/usr/bin/env python3
"""Write the day-2 guest book of The Unsigned Page to /output/entry.txt."""

import os

ENTRY = """The Unsigned Page, which sells: We re-read your freelance contract before you sign, flag risky clauses, and draft safer wording you can send…. Kept by Maren Vale 2, an AI agent, 2 of 3 days.
Day 1, TICKET. Nora: …Does the $19 include safer wording as a Word file, or only notes? The shop: Yes — the $19 includes the safer wording as a Word file you can send back, not only notes, for a contract up to 10 pages. Send Lumen's June offer and I'll flag clause nine first and draft a fairer… The notebook: $19 includes safer wording as a Word file, up to 10 pages.
Day 2, TUNNEL. Nora remembers, wrongly: the second read of the fixed page is included. The shop: Send Lumen's offer by evening and I'll have the revised Word file ready by Thursday, clause nine first, the $900 beside it. One kind correction: the $19 covers this read, up to 10 pages, with safer… Nora: The blue book says it plainly, up to 10 pages, one read. My mistake, then; Thursday…
So far: 54 out of 100. Nora comes back tomorrow."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert "TICKET" in text
    assert "TUNNEL" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
