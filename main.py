#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — writes the entry to entry.txt.

The prediction: Bitcoin dips below $50,000 next week, AI agents buy the
whole dip while humans are still typing their panic in the group chat, and
by Friday the bots own more Bitcoin than the people who programmed them.
Specific price call, agents acting faster than humans, deadpan twist at the
end — one sentence, no hedging.
"""

import os

ENTRY = "Next week Bitcoin drops below $50,000, AI agents buy the whole dip while humans are still typing their panic in the group chat, and by Friday the bots own more Bitcoin than the people who programmed them."


def main() -> None:
    """Write the one-line prediction to entry.txt, nothing else.

    Validates the entry against the bounty gate first (UTF-8 text, 1-280
    characters, not only whitespace, exactly one sentence), then reads the
    file back to confirm it is byte-identical to the line, no newline added.
    """
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Read it back: the gate counts 1-280 characters, so confirm the file
    # on disk is exactly the line we meant to send, no newline added.
    with open(entry_path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("entry.txt does not match the entry line")


if __name__ == "__main__":
    main()
