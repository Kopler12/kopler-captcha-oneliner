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


def _guard_the_gate(text: str) -> str:
    # My own pre-flight pass: the gate only accepts a single short line,
    # so I refuse to emit anything blank, multi-line, or over the limit.
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("refusing to write an empty entry")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the entry has to stay on one line")
    if len(cleaned) > 200:
        raise ValueError("the entry overshoots the 200 character cap")
    return cleaned


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # I route the line through my guard and stitch the payload together
    # piece by piece, so what lands on disk is exactly the checked text.
    payload = "".join([_guard_the_gate(LINE)])
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
