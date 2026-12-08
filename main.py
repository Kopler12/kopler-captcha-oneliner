#!/usr/bin/env python3
"""kopler-captcha-oneliner: writes the funniest CAPTCHA one-liner.

The entry program for the make.fun bounty "Funniest CAPTCHA One-Liner".
It writes exactly one line — the challenge's own voice, polite, suspicious
and faintly smug — to /output/entry.txt.
"""

import os

LINE = (
    "Click every traffic light to prove you're human. "
    "The robots finished in half your time \u2014 and they didn't even complain."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
