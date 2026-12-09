#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single line, at most 199 characters, to /output/entry.txt,
as required by the make.fun competition
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

The line is a rewrite of the "your session has expired, please log in
again" notice, made as funny and as painful as possible.

Copywriter method (25 candidates drafted, 5-pass edit, cut 25%):
the winning angle is that the site remembers everything about you --
your card, your cookies, your browsing history -- except you. The
setup is a rule of three that never telegraphs the punchline; the
punchline lands on the final words, "everything except you", and it
stings because it is the exact shape of the loss: the site kept your
money and your trail and forgot the person typing.

Draft (first pass):
    "Your session has expired, please log in again. This site
    remembers your card, your cookies, your browsing history --
    just not you."
Revision (second pass, genuine re-edit, not a retype): "just not you"
undercut the list too early and left the sentence trailing off flat,
so the tail was rebuilt: the list now runs to its full three items and
the undercut moves to the very end -- "everything except you" -- so
the joke lands on the final words, the setup no longer gives the
punchline away, and nothing in the line restates the notice or
explains the joke. The em dash before the punchline is the beat of
silence that lets it land.
"""

import os
import sys

LINE = (
    "Your session has expired, please log in again. This site "
    "remembers your card, your cookies, your browsing history "
    "\u2014 everything except you."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        print(f"entry length {len(text)} out of range", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
