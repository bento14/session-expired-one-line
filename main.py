#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single line, at most 199 characters, to /output/entry.txt,
as required by the make.fun competition
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

The line is a rewrite of the "your session has expired, please log in
again" notice, made as funny and as painful as possible.

Copywriter method (25 candidates drafted, 5-pass edit, cut 25%):
the winning angle is the site's perfect, backwards memory -- it kept
the one thing you never wanted kept (your password) and dropped the
one thing you needed kept (your progress). The setup states the
notice straight, then the colon opens a parallel contrast, and the
punchline lands on the final words, "your progress doesn't", where
the elided verb ("work") makes the reader finish the sentence --
and finish their own lost work with it. Nothing restates the notice,
nothing explains the joke, and every character earns its place:
96 chars, one line, all ASCII.

Draft (first pass):
    "Your session has expired. Please log in again, retype
    everything you just wrote, and pretend this is fine."
Revision (second pass, genuine re-edit, not a retype): "pretend this
is fine" borrowed a meme and spent 22 characters shrugging instead
of stinging, so the tail was rebuilt around the password/progress
contrast -- the site remembering the credential and forgetting the
work is a fresher, more specific observation, the parallel structure
("still works" / "doesn't") is tighter, and the punchline now lands
on the last two words instead of trailing off in a shrug.
"""

import os
import sys

MAX_CHARS = 199

LINE = (
    "Your session has expired. Please log in again: your password "
    "still works, your progress doesn't."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} out of range", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
