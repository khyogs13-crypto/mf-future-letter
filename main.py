"""Letter to Your Future Self: One Crypto Lesson.

Writes one short, original letter to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: the same text every run.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold half your bag at 2 a.m. because a stranger's "
    "chart said the top was in? You woke up to green candles and a hollow "
    "feeling - not from the money, but because someone else's fear had "
    "decided for you.\n"
    "\n"
    "From then on you promised: no trade after midnight, no decision borrowed "
    "from a timeline. Write the plan down first, then let the market do what "
    "it does.\n"
    "\n"
    "Years later, I hope you kept that promise. "
    "The coins changed. The rule didn't.\n"
    "\n"
    "- You, December 2026\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
