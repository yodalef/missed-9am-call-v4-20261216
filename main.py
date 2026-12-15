"""One-line excuse for missing the 9 AM call.

The mishap stays at the desk itself: furniture failure, timed just
badly enough to swallow the whole call.
"""

import os

# The excuse, kept sendable and inside the character gate.
# The 8:57 timestamp does the believability work: three minutes
# before the call is exactly when furniture would betray you.
EXCUSE = (
    "Sorry I missed the 9 AM call - my chair lost a wheel at 8:57 "
    "and I spent the whole hour wedged under my own desk."
)

CHAR_LIMIT = 120


def deliver() -> None:
    if not 1 <= len(EXCUSE) <= CHAR_LIMIT:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, gate is {CHAR_LIMIT}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {len(EXCUSE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    deliver()
