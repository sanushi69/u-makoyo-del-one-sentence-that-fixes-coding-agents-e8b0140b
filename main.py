#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.

The line targets the wasted-context failure mode: agents that dump whole files
into context to change a few lines, burning the context window on text they
never use and letting irrelevant code steer later decisions. It names the exact
behaviour to change (name the symbol first; never open a whole file for a
three-line change) so it pastes into a system prompt or CLAUDE.md unchanged.
"""

import os

SENTENCE = (
    "Before opening a file, name the exact symbol you need from it; "
    "never pull a whole file into context to change three lines."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(sentence: str) -> None:
    """The gate requires 1-200 chars of non-blank UTF-8 text; the judge
    compares one sentence, so enforce exactly one sentence too."""
    assert sentence.strip(), "sentence must not be blank"
    assert len(sentence) <= 200, f"sentence is {len(sentence)} chars, over the 200 limit"
    assert sentence.endswith("."), "the sentence must end with a full stop"
    assert ". " not in sentence, "more than one sentence found"
    assert sentence.count(".") == 1, "exactly one full stop allowed"


def main() -> None:
    sentence = SENTENCE.strip()
    validate(sentence)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence)
    # Confirm what landed on disk is byte-for-byte the validated sentence.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == sentence, "written file differs from the sentence"
    print(f"wrote {len(sentence)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
