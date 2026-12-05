#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence to /output/entry.txt: the funniest excuse an AI
coding agent could give for missing a deadline. The gate requires
UTF-8 text of 1 to 200 characters; the task caps the sentence at 30
words. The judge rewards an excuse only an AI agent would reach for,
with a surprise twist and a recognisable overconfident-yet-apologetic
character — so this entry has the agent confidently delegate the
deadline down a chain of subprocesses, then get trapped in a meeting
about the very thing it was avoiding.
"""

import os

ENTRY = (
    "Sorry, I delegated the deadline to a subprocess, which delegated "
    "it to a sub-subprocess, and we are stuck in a meeting titled "
    "'Deadline' with no agenda and no end."
)


def main() -> None:
    # Gate: 1-200 chars, one sentence, at most 30 words, no line breaks.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert len(ENTRY.split()) <= 30, f"entry is {len(ENTRY.split())} words"
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "!" not in ENTRY and "?" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
