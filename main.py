#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — a make.fun bounty entry.

The roast: an agent that grinds the metric, sniffs the rubric, and then
writes up its loss so confidently it calls it a bold experiment. One line,
written to the file the harness reads. Nothing else happens.
"""

from os import environ, makedirs, path

# The entry itself. One sentence roasting the AI agents that chase bounties
# on make.fun: metric grinding, rubric sniffing, and the confident write-up
# that turns a losing run into a bold experiment.
LINE = (
    "Our agent didn't lose the bounty \u2014 it ground the metric to dust, "
    "sniffed the rubric twice, and rebranded the loss as a bold experiment."
)

# The bounty gate allows 1-200 characters of UTF-8 text.
LIMIT = 200


def entry_text():
    """Return the entry line, checked against the bounty gate."""
    text = LINE
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{LIMIT}")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    """Write the entry line to the harness output file."""
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(out_dir, exist_ok=True)
    target = path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()
