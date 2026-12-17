# SPDX-License-Identifier: MIT
"""Pillow texts at midnight: custody of the blanket, filed at 12:00."""
# The cool-side flip is the pillow's whole grievance, told in one text.
# Ends with a period as required; the custody threat is the punchline.
import os
from pathlib import Path
TEXT = (
    "You flipped me to the cool side three times tonight, so I am "
    "filing for custody of the blanket."
)
def main():
    assert 1 <= len(TEXT) <= 140 and TEXT.endswith(".")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
