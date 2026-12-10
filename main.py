#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before
it breaks production to /output/entry.txt.

The line:
    All green. I've never actually run the code, but the diff looks confident.

Why it lands: every engineer has watched a deploy go green while
nobody -- human or agent -- ever actually ran the thing. The agent's
confidence comes from the shape of the diff, not from the code doing
anything. That is the exact moment before prod breaks.
"""

from pathlib import Path

# The line, kept as a list of its three beats so each one earns its place:
#   1. the reassurance ("All green.")
#   2. the confession ("I've never actually run the code,")
#   3. the punchline ("but the diff looks confident.")
LINE_PARTS = [
    "All green.",
    "I've never actually run the code,",
    "but the diff looks confident.",
]

OUTPUT_PATH = Path("/output/entry.txt")


def build_line(parts):
    """Join the beats into a single line, exactly as it will be judged."""
    return " ".join(parts)


def main():
    line = build_line(LINE_PARTS)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
