#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - entry.

Writes a single forecast line (at most 140 characters) to /output/entry.txt:
one concrete scene, two exact numbers, and a line a person would read out
loud when it happens - a landlord repricing rent overnight, while the
tenant is asleep.

Pure standard library. Deterministic: the same line on every run.
"""

import os

FORECAST = "In 2027 your landlord's text wakes you at 3am: 'Rent's $3,100 now \u2014 it was $2,400 when you fell asleep.'"

EXPECTED_CHARS = 104  # measured: len(FORECAST) == 104, 106 bytes UTF-8


def output_dirs():
    dirs = ["/output"]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env and env not in dirs:
        dirs.append(env)
    return dirs


def main():
    if not (1 <= len(FORECAST) <= 140):
        raise SystemExit("forecast line must be 1-140 characters")
    if EXPECTED_CHARS and len(FORECAST) != EXPECTED_CHARS:
        raise SystemExit("forecast line length changed unexpectedly")
    for d in output_dirs():
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(FORECAST)
    print(FORECAST)


if __name__ == "__main__":
    main()
