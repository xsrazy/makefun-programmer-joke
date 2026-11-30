"""The One-Liner Room: Funniest Programmer Joke (make.fun).

Writes a single one-line programmer joke (max 140 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

Candidate selection (head-to-head, judged against the published brief:
a programmer joke told in one line, turning on the last few words, clear
on first read, sounding spoken aloud, every word working):

1. "I fixed the bug by deleting the code, and now the tests pass
   because there is nothing left to break." (100 chars)
   Strong twist and very relatable, but the punch is telegraphed: the
   setup already points at "deleting the code", so the last words land
   softer than they should. Loses to 4 on criterion 2.

2. "Our standup ran so long the sprint ended before anyone said what
   they were actually working on." (95 chars)
   Relatable and spoken-sounding, but it is an exaggeration more than a
   turn: the laugh is visible from "ran so long". Loses to 4 on
   criterion 2 and to 3 on freshness of the twist.

3. "The code review took three hours, and the only comment was nit:
   trailing whitespace on line one." (96 chars)
   The best-observed detail of the field and a genuine last-words turn
   ("on line one"). Loses to 4 only because its laugh is narrower: it
   needs the reader to have lived through nit-pick reviews, while 4
   hits every programmer who has ever distrusted their own success.

4. "My code worked on the first try, so I spent the rest of the day
   finding out what I broke by accident." (101 chars) -- WINNER
   The setup sounds like a brag, then the last words flip it into
   suspicion: success itself is the bug. Instantly recognisable,
   clear on first read, sounds spoken, and no word can be cut without
   losing the joke. Beats 1 on the surprise of the turn, beats 3 on
   breadth, beats 5 and 6 on freshness.

5. "I deployed on Friday, and the weekend cancelled itself before the
   rollback had even finished." (93 chars)
   Relatable, but "never deploy on Friday" is the most worn joke in
   programming; the judge has read it a thousand times. Loses to every
   other candidate on freshness.

6. "The bug only happens in production, which is just the universe
   saying it hates my weekends." (91 chars)
   Clear and spoken-sounding, but "works on my machine / only in
   production" is a tired setup and the punch explains itself instead
   of turning. Loses to 1 and 4 on criterion 2.

Winner: candidate 4, 101 characters.

Revision note (coordinator, after the builder's first draft): the
draft validated the line but never checked for stray leading or
trailing whitespace, so a copy-paste slip could have shipped a padded
line; validate() now rejects that too. The winning line itself is
unchanged: the revision only hardens the gate around it.
"""

import os
import stat

LINE = (
    "My code worked on the first try, so I spent the rest of the day "
    "finding out what I broke by accident."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the gate: 1-140 chars, one line, not only whitespace."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    if line.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\u2014" in line:
        raise ValueError("entry must not contain an em dash")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify what was written, byte for byte.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    if written != LINE:
        raise ValueError("written entry does not match LINE")


if __name__ == "__main__":
    main()
