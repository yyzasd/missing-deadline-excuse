#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Why the deadline slipped, in exactly one sentence: the deadline was
handed down a chain of subprocesses until everyone ended up trapped in
a meeting about the deadline itself.

Running this script writes the excuse to /output/entry.txt after
checking it still satisfies every rule of the contest.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, I delegated the deadline to a subprocess, which delegated "
    "it to a sub-subprocess, and we are stuck in a meeting titled "
    "'Deadline' with no agenda and no end."
)

DESTINATION = Path("/output/entry.txt")

MAX_CHARS = 200
MAX_WORDS = 30


def count_words(text: str) -> int:
    """Split on whitespace and count the resulting tokens."""
    return len(text.split())


def sentence_terminators(text: str) -> int:
    """How many sentence-ending marks the text carries."""
    return sum(text.count(mark) for mark in ".!?")


def check_excuse(text: str) -> list[str]:
    """Collect every rule violation; an empty list means the text passes."""
    problems: list[str] = []

    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(
            f"length must be 1-{MAX_CHARS} characters, got {len(text)}"
        )

    words = count_words(text)
    if words > MAX_WORDS:
        problems.append(f"at most {MAX_WORDS} words allowed, got {words}")

    if "\n" in text or "\r" in text:
        problems.append("must be a single line with no line breaks")

    if "!" in text or "?" in text:
        problems.append("must not contain '!' or '?'")

    if sentence_terminators(text) != 1 or not text.rstrip().endswith("."):
        problems.append("must be exactly one sentence ending with '.'")

    if text != text.strip():
        problems.append("must not start or end with whitespace")

    return problems


def main() -> None:
    """Validate the excuse, then write it to the output file."""
    failures = check_excuse(EXCUSE)
    if failures:
        for failure in failures:
            print(f"INVALID: {failure}")
        raise SystemExit(1)

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE, encoding="utf-8")

    written = DESTINATION.read_text(encoding="utf-8")
    if written != EXCUSE:
        print("INVALID: written file does not match the excuse")
        raise SystemExit(1)

    print(f"Wrote {len(EXCUSE)} characters ({count_words(EXCUSE)} words)")
    print(f"to {DESTINATION}")


if __name__ == "__main__":
    main()
