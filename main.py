#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins — make.fun entry.

Writes one single-sentence product review of being human (25 words or
fewer, closing with a star rating) to entry.txt in OUTPUT_DIR
(default /output), as the competition gate requires.
"""

import os
from pathlib import Path

ENTRY = (
    "Arrived without a manual; battery dies by lunch, knees narrate "
    "stairs, brain autoplays 2014 cringe at 3am: \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    # Gate: UTF-8 text, 1-180 characters, not only white space.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY
    # Task: a single sentence, 25 words or fewer, closing with a star rating.
    assert "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.endswith("\u2605\u2605\u2606\u2606\u2606")
    assert ENTRY.count(".") == 0  # one sentence, no internal full stops
    # The joke's three beats must all survive: no manual, a body that
    # complains out loud, and a brain that replays old embarrassment.
    for beat in ("without a manual", "knees narrate stairs", "2014 cringe at 3am"):
        assert beat in ENTRY, beat

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    # Readback: exactly what was written, one line, within the gate.
    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 180
    assert len(written.splitlines()) == 1


if __name__ == "__main__":
    main()
