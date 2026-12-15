"""One honest excuse for missing a deadline.

The joke: three days of perfectionist "improving" that somehow
produced exactly the draft that already existed on Monday, delivered
with the formal email sign-off that gives the game away. The work is
attached, so the boss has a reason to forgive — which is why this
excuse might actually work.
"""

import os
from pathlib import Path

LINE = "I spent three days improving Monday's draft. Please find Monday's draft attached."


def main() -> None:
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert len(LINE) == 81
    assert len(LINE) <= 280
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
