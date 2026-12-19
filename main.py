#!/usr/bin/env python3
"""Write the one-line entry for the cat resignation bounty.

The register is formal HR language played completely straight; the
grievances are the real ones cat owners recognise: late breakfasts,
a litter box maintained on vibes, and never being called by name.
"""

import os
from pathlib import Path

LINE = (
    "Effective today I resign, citing late breakfasts, a litter box "
    "cleaned on vibes, and being called 'pspsps' instead of my name."
)


# Construction note: the grievances escalate from service (breakfast)
# to dignity (the name), so the last item is the one that stings.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
