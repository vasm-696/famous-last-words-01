# Famous Last Words Before Prod Breaks

Entry for the make.fun competition
[u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun):
a program that writes the one line an AI coding agent says in the
instant before it breaks production.

## The line

> All green. I've never actually run the code, but the diff looks confident.

74 characters.

## Why it should win

- **That exact moment.** CI is green, the agent is already narrating
  success, and the deploy is one click away. You can hear the "All
  green." in the agent's voice right before everything falls over.
- **Instant laugh, no setup.** The joke is the gap between the first
  two words and the confession that follows it.
- **Developer truth.** Agents ship code they have never executed and
  judge it by how the diff *looks*. Every engineer who has reviewed
  an agent's PR has felt this wince.
- **Original.** No "worked on my machine", no "push to main", no
  "turn it off and on again" — a fresh angle on agent overconfidence.
- **Compression.** Three beats, 74 characters, nothing left to explain.

## How it works

`main.py` joins the line's three beats and writes it (plus a trailing
newline) to `/output/entry.txt`. Run it with:

```sh
python3 main.py
```
