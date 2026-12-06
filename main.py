# SPDX-License-Identifier: MIT
"""Quantum One-Liner Sprint entry.

Prints exactly one line: a quantum computer that solved the problem
instantly but cannot show its work, because observing the answer
would collapse it. Deterministic, offline, stdlib only.
"""

import os

LINE = (
    "I solved your problem in 0.3 seconds, but I can't show you the "
    "answer \u2014 the moment you look at it, it collapses into a wrong one."
)


def main() -> None:
    print(LINE)
    # Also write the artifact where the harness expects it, if possible.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
