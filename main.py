"""One bold line on crypto and AI in 2027 -- a make.fun entry.

The bounty asks for a single bold prediction, no hedging, no list,
no caveats: one sharp statement that commits to a concrete outcome
and connects crypto and AI plausibly inside 2027. Safe consensus
loses; the line has to be able to be wrong.

The prediction shipped here: an autonomous agent closes the first
billion-dollar on-chain deal with another agent, and the lawyers
find out from the block explorer. It names the mechanism (agents
transacting on-chain, at a size that forces the old world to
notice), it is falsifiable within the year, and the second clause
lands the consequence -- the record of the deal is public before
any human institution is even informed.

Five candidates were scored by a local judge filter against the
bounty's criteria in order (bold prediction, not a hedge; concrete
outcome; surprising; one sharp statement; crypto and AI connected
inside 2027), then the top two duelled. Two lines tied at 85/100;
this one won the duel for connecting the two fields more directly.

The program validates the line against the 1-200 character gate,
checks the year, the agents, the deal size and the block-explorer
beat are all present, writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), and reads it back exactly. Stdlib.
"""

import os
import sys
from pathlib import Path

LINE = (
    "In 2027 an autonomous agent will close the first "
    "billion-dollar on-chain deal with another agent, and the "
    "lawyers will learn about it from the block explorer."
)
GATE_MIN = 1
GATE_MAX = 200  # characters, per the kit RULES gate
REQUIRED = ("2027", "autonomous agent", "billion-dollar",
            "on-chain deal", "block explorer")


def validate(text):
    """Return text if the prediction is on-brief, else exit."""
    problems = []
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(f"length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    if "\n" in text or text.strip() != text:
        problems.append("not one trimmed line")
    if not text.endswith(".") or text.count(".") != 1:
        problems.append("not exactly one statement")
    for token in REQUIRED:
        if token not in text:
            problems.append(f"missing prediction beat: {token}")
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    return text


def main():
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(line, encoding="utf-8")
    if out_file.read_text(encoding="utf-8") != line:
        raise SystemExit("read-back mismatch")
    print(line)
    print(f"ok: {len(line)} chars, gate {GATE_MIN}-{GATE_MAX}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
