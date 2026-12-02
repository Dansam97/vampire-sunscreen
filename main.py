"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (1-199 UTF-8 chars) selling sunscreen to a vampire
to /output/entry.txt. Python 3.13 standard library only.
"""

import os

ENTRY = (
    "Six centuries of dodging brunch ends today \u2014 one dab of SPF 50 "
    "and the sun stops being your sworn enemy. "
    "Buy the bottle, keep the fangs."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
