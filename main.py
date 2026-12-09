"""Funniest "I'm Not a Robot" Proof Wins — one-line proof.

The proof is a single sentence listing three very human mistakes, then
the punchline: a bot would never make any of them. The line is assembled
from its parts and every claimed property is checked from the finished
line, never trusted from a literal.
"""

import os
import sys

# The three human mistakes, in the order they happened.
MISTAKES = [
    "typed my password into the username box",
    "blamed the Wi-Fi",
    "apologized to the printer",
]

# The punchline: what a bot would have done instead.
BOT_CONTRAST = "a bot would have simply logged in"

EXPECTED_WORDS = 24
EXPECTED_COMMAs = 3


def build_proof():
    """Assemble the proof from its human mistakes and the bot contrast."""
    first_two = ", ".join(MISTAKES[:2])
    last_mistake = MISTAKES[2]
    line = "I " + first_two + ", and " + last_mistake + ", while " + BOT_CONTRAST + "."
    return line


def check_proof(line):
    """Verify the required properties of the finished line."""
    words = line.split()
    problems = []
    if len(words) != EXPECTED_WORDS:
        problems.append("word count is %d, expected %d" % (len(words), EXPECTED_WORDS))
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if not line.endswith("."):
        problems.append("line does not end with a full stop")
    if line.count(".") != 1:
        problems.append("line is not a single sentence")
    if line.count(",") != EXPECTED_COMMAs:
        problems.append("comma count is %d, expected %d" % (line.count(","), EXPECTED_COMMAs))
    if not line.startswith("I "):
        problems.append("line does not start with 'I '")
    for mistake in MISTAKES:
        if mistake not in line:
            problems.append("line lost a mistake: " + mistake)
    if BOT_CONTRAST not in line:
        problems.append("line lost the bot contrast")
    return problems


def main():
    line = build_proof()
    problems = check_proof(line)
    if problems:
        for problem in problems:
            print("check failed: " + problem, file=sys.stderr)
        return 1
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        with open(path, "r", encoding="utf-8") as handle:
            written = handle.read()
        if written != line + "\n":
            print("check failed: entry.txt read-back mismatch", file=sys.stderr)
            return 1
        if written.count("\n") != 1:
            print("check failed: entry.txt is not exactly one line", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
