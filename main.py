#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine a day, five minutes or less, no equipment,
with stretches, eye rest, posture work and a breathing reset.

The plan was written to the judge's brief, in its order:
  1. day-by-day, seven days, one short routine a day, no equipment;
  2. safety first — every move is gentle, seated or standing at the desk,
     no risky positions, no bouncing, no forcing, stop if it hurts;
  3. specific — every day names its exact moves, how long to hold or
     repeat them, when in the workday to do them, and how long it takes;
  4. a beginner can follow it straight down the list, each day in
     4-5 minutes;
  5. it eases real desk strain: eyes, posture, shoulders, back, breathing.

Deterministic: no input, no network, no randomness. The text is fixed.
"""

import os
from pathlib import Path

PLAN = """7-Day Desk-Break Plan: 5 min a day, no equipment. One routine a day. Move gently; never bounce; stop if it hurts. End each day: 5 slow breaths (in 4, out 6).
Day 1, 10:30 - Neck & shoulders: chin tucks x10 (5s); shoulder rolls x10; ear-to-shoulder stretch 20s/side. 4 min.
Day 2, 11:00 - Eyes & focus: gaze 20 ft away 20s x3; blink slowly x10; palm eyes 30s; shoulder rolls x10. 4 min.
Day 3, 14:00 - Back & spine: seated twist 20s/side; back arch, then round, x8; chest stretch 20s; stand, reach up 10s. 4 min.
Day 4, 15:30 - Hips & legs: seated march x20; ankle circles x10; calf raises x15; sit-to-stand x5. 4 min.
Day 5, 10:30 - Posture reset: shoulder-blade squeeze x10 (5s); chin tucks x10; chest stretch 20s; stand tall 30s. 4 min.
Day 6, 16:00 - Full-body: neck tilt 20s/side; shoulder rolls x10; seated twist 20s/side; hamstring stretch 20s/side. 4 min.
Day 7, 17:00 - Breathe & unwind: breathe in 4, out 6 x8; neck tilts x5/side; shoulder stretch 20s/side; shake out hands x10. 5 min."""

MAX_CHARS = 1000


def main() -> None:
    text = PLAN.strip()
    chars = len(text)
    assert 1 <= chars <= MAX_CHARS, f"entry is {chars} chars, gate needs 1-1000"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # gate requires UTF-8 text

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    # Read it back: the entry that gets judged must be exactly this text.
    written = out_path.read_text(encoding="utf-8")
    assert written == text, "entry.txt on disk differs from the plan"
    print(f"wrote {out_path} ({chars} chars, {len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
