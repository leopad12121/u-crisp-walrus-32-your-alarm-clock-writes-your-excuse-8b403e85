#!/usr/bin/env python3
"""Write the alarm clock's excuse note to /output/entry.txt.

The competition asks for one funny line, 1 to 200
characters: the excuse note an alarm clock would write
for making its owner late, in the clock's own voice.
Eight candidates were drafted (see CANDIDATES.md); the
winner has the owner press snooze with his whole palm
at 7:04 and whisper "We're cool, right?" — the clock
answers that they were not cool, and that it rang
three more times into a pillow. The pillow is the
named detail: it is where the ringing actually died,
muffled to nothing while the owner slept on.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory
for local tests; by default the entry is written to
/output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "He's late because at 7:04 he looked me in the face, "
    "pressed snooze with his whole palm, and whispered, "
    "'We're cool, right?' We were not cool. "
    "I rang three more times into a pillow."
)


def main() -> None:
    assert TEXT.strip(), "entry must not be only white space"
    assert 1 <= len(TEXT) <= 200, f"length {len(TEXT)} outside 1-200"
    assert "snooze" in TEXT, "the note must name the snooze"
    assert "pillow" in TEXT, "the named detail must stay"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(TEXT)} chars to {entry_path}")


if __name__ == "__main__":
    main()
