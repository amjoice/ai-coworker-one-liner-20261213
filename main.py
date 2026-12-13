"""AI Coworker One-Liner Sprint entry.

Candidates drafted and compared for brevity, a concrete workplace
scene, and a twist in the final clause:
  1. Standup with my AI coworker is just me reading its apology
     out loud while it generates another one.
  2. My AI coworker has read every document in the company and
     still asks where the document is.
  3. I promoted my AI coworker; now it delegates everything back
     to me and calls it "human in the loop."
Candidate 3 won: delegation back to the human is fresher than the
common apology/hallucination jokes. A second pass replaced the
promotion setup with a mirrored job swap ("do my job" / "doing
its job"), so the quoted phrase lands as a rebrand punchline
instead of a plain label. Final line: 99 characters, one line.
"""

import os

LINE = (
    "I hired an AI coworker to do my job; now my job is doing "
    "its job, rebranded as 'human in the loop.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
