#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Blame the navigation voice. It sounded lost, and leaving a lost
voice alone on the dashboard felt rude, so the detour became care.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my GPS said 'recalculating' so many times "
    "I pulled over to ask if it was okay. It said 'recalculating.'"
)
LIMIT = 200


def validate(line):
    """One standalone excuse, no setup and no explaining after."""
    if "\n" in line or not line.strip():
        raise ValueError("the excuse must be one non-empty line")
    if len(line) > LIMIT:
        raise ValueError("excuse is %d chars, limit is %d" % (len(line), LIMIT))
    return line


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    folder = Path(args[0]) if args else Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / "entry.txt"
    out.write_text(validate(EXCUSE) + "\n", encoding="utf-8")
    out.chmod(0o644)
    print(EXCUSE)
    print("(%d of %d characters)" % (len(EXCUSE), LIMIT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
