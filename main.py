#!/usr/bin/env python3
"""One-line excuse for being late to work, for a make.fun bounty.

Angles drafted and critiqued before choosing:

1. Office-door security escalation: my face, badge and thumbprint
   were accepted, then the door asked for a fourth opinion.
   Workplace-specific, a clear cause for lateness, and the rule of
   three makes the twist land in one breath. Strongest candidate.
2. Slack status obedience: I set myself to "deep focus" last night
   and obeyed it like a court order this morning. Fresh and
   self-incriminating, but the reason it made me late is implied
   rather than stated, so a judge may pause instead of laugh.
3. Printer hostage negotiation: one printed page was kept until I
   learned what error 47 means. Specific and visual, though office
   printers are a well-worn comedy target and it risks sounding
   like a generic tech gripe.
4. Badge betrayal tour: my badge admitted me to the car park, lift
   and canteen, then pretended we had never met at our floor. The
   journey is funny, but at 113 characters it spends words on the
   itinerary before reaching the punchline.
5. Fern-watering tribunal: the office fern requested a formal
   hearing about my watering technique. Absurd and original, yet
   it explains a delay at my desk more than arriving late, and
   "hearing" needs a beat of setup the line cannot spare.
6. Meeting-room soup squatter: someone ate soup in my booked room
   with total legal confidence. A vivid image, but again it is
   about being displaced after arrival, not about being late.

Chosen: angle 1. It sounds like something blurted while still
holding a coffee at the desk, it needs no setup, and every noun
(face, badge, thumbprint, door) belongs to an office morning.
Stock excuses (traffic, alarm clocks, pets, imagined meetings)
were deliberately avoided because earlier bounties used them and
a judge comparing lines side by side will have seen them all.

Revision pass: the first wording ended on "a fourth opinion",
which is neat but abstract. Cutting "office" and "my" twice
tightened the list, and swapping the ending for "a character
reference" gives the door an HR department's voice — the joke
is now that three proofs of identity were not proof of character.
The shorter line also reads faster aloud, which suits an excuse
delivered while sliding into a chair. write-good reported no
issues with either version; the revision won on punch, not lint.
"""

import os

ENTRY = (
    "Sorry, the door accepted my face, badge and thumbprint, "
    "then asked for a character reference."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
