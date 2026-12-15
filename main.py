"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Entry for the make.fun bounty "Missed the 9 AM Call? Best One-Line Excuse Wins" ($2 pool,
top 3 paid). Running this program writes /output/entry.txt
as UTF-8: 1 to 120 characters, one line — an excuse for missing a 9 AM call, believable enough to sting and funny enough to be forgiven.

The judge weighs the entries in this order:
1. Is a one-line excuse for missing a 9 AM call, a single line someone would actually send: anything drifting to another occasion or stretching past one line loses to any one-line excuse for missing a 9 AM call.
2. Sounds believable: a real person could plausibly have lived it this morning without the story falling apart
3. Lands a laugh: the humour is fresh and the punch arrives inside the line itself
4. Stays tight: the whole excuse fits one line with no padding, backstory or explanation bolted on
5. Avoids the worn standards: no alarm clock, traffic or oversleeping unless twisted into something new

Selection: five candidates went through the local judge
filter with those criteria verbatim and in order; this
excuse came out on top at 77/100 (heuristic fallback,
local model unavailable).

Why this one: It confesses the most recognisable modern failure: being mentally present five minutes early, rehearsing the call instead of joining it, and surfacing seven minutes late. The two clock times make it specific enough to have happened this morning, the twist arrives inside the line with no explanation bolted on, and it dodges the worn alarm-clock, traffic and oversleeping standards entirely.
The beats check below guards the key phrases, so an edit
that drops any of them fails loudly instead of shipping a
flatter excuse.

Revision guard (criteria 2 and 5): both clock times must
appear exactly once and the worn alarm/traffic/oversleeping
standards are banned, so the excuse stays believable for
this morning and fresh rather than stock.
"""

import os
from pathlib import Path

LINE = 'Sorry, I was on the call at 8:55 — in my head, rehearsing being on the call, until 9:07.'


def validate(text: str) -> None:
    """Hold the excuse to the gate and to its own beats."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"excuse must be 1-120 characters, got {len(text)}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("excuse must round-trip losslessly as UTF-8")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if text != text.strip() or "  " in text:
        raise ValueError("excuse must have clean single spacing")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("excuse must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("excuse must not contain control characters")
    for beat in ("Sorry, I was on the call at 8:55",
                 "in my head",
                 "rehearsing being on the call",
                 "until 9:07."):
        if beat not in text:
            raise ValueError(f"excuse is missing its beat: {beat}")
    positions = [text.index(beat) for beat in ("Sorry, I was on the call at 8:55",
                 "in my head",
                 "rehearsing being on the call",
                 "until 9:07.")]
    if positions != sorted(positions):
        raise ValueError("excuse beats are out of order")
    # Revision: each clock time once; no worn standards.
    for stamp in ("8:55", "9:07"):
        if text.count(stamp) != 1:
            raise ValueError(f"clock time must appear once: {stamp}")
    lowered = text.lower()
    for worn in ("alarm", "traffic", "overslept",
                 "oversleeping", "snooze"):
        if worn in lowered:
            raise ValueError(f"excuse uses a worn standard: {worn}")
    if not text.startswith("Sorry,"):
        raise ValueError("excuse must open as a sent apology")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    landed = path.read_text(encoding="utf-8")
    validate(landed)
    if landed != LINE:
        raise ValueError("entry.txt does not match the intended excuse")
    print(landed)


if __name__ == "__main__":
    main()
