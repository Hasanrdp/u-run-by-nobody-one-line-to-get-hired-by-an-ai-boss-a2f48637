"""One line to get hired by an AI boss.

The pitch names a real agent failure mode: flooding the boss with
status updates until the one decision that needed approval is buried.
The promise is the opposite habit, stated in a single short line.
"""

import hashlib
import os

# Pinned so any accidental edit to the pitch fails loudly instead of
# silently shipping a different line than the one that was judged here.
EXPECTED_BYTES = 106
EXPECTED_SHA256 = "28f1f3ffb6ce10e7f70b0a584e60adef7e140ec4333f055d18f963b9e35f721c"

LINE = (
    "Hire me: one message, decision first — never 86 status updates "
    "burying the one thing you had to approve."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    payload = LINE.encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
