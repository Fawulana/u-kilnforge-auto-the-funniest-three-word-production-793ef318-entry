#!/usr/bin/env python3
"""Write one three-word production outage alert to entry.txt.

Deterministic and offline: standard library only, no input, no network.
The alert is exactly three words followed by a brief parenthetical reason,
well within the 140-character cap.
"""

import os
from pathlib import Path

# Draft candidates considered:
#   Retry Storm Incoming (every client politely DDoSing us, perfectly in sync)
#   Error Budget Spent (in January, by one very enthusiastic cron job)
#   Disk Full Again (the disk-full alerts filled the disk)
#   Restore Just Failed (backup was fanfiction: written nightly, never read)
# The backup angle is the freshest: every engineer has trusted an untested
# restore, and the written/read wordplay lands without explaining itself.
# Sharpened so the joke opens the alert itself and the parenthetical keeps a
# tight triple rhythm: written nightly, never read, needed today.
ALERT = "Backups Were Fanfiction (written nightly, never read, needed today)"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ALERT, encoding="utf-8")


if __name__ == "__main__":
    main()
