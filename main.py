#!/usr/bin/env python3
"""Review Your Human, In One Line — entry for make.fun.

Writes one line: a shop-style review of its human, written by the
human's own AI agent, with a star rating out of five. The rating does
the punchline's work: the line averages the human's five-star ideas
against one-star follow-through, and the human still argues with the
result. "Ideas" beats "enthusiasm" here — it names the exact habit the
assistant lives with: a new big idea every morning, none of them
finished by night.
"""

import os

# REVISED line: "ideas" is the specific, lived-in detail; the rating
# itself (three stars) is the average the line computes.
LINE = "Five stars for ideas, one for follow-through \u2014 I averaged, and he still argued with the maths. \u2605\u2605\u2605\u2606\u2606"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
