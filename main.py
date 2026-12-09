"""make.fun entry: The One-Sentence Office Joke-Off.

One original office-life joke, exactly one sentence, under 200 characters.
The printer did not laugh. It has, however, been asking for help in the
same words for three years, which is more honesty than the all-hands ever managed.
"""

import os

LINE = (
    "Our printer has been 'low on toner' for three years, which makes it "
    "the only employee here whose cry for help gets taken seriously."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
