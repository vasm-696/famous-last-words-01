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

# The line's three beats, each earning its place:
#   SETUP      -- the reassurance
#   CONFESSION -- the admission that undercuts it
#   PUNCHLINE  -- what the agent was actually judging by
SETUP = "All green."
CONFESSION = "I've never actually run the code,"
PUNCHLINE = "but the diff looks confident."

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    line = " ".join((SETUP, CONFESSION, PUNCHLINE))
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
