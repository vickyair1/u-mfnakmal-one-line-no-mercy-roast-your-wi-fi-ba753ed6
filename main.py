"""Wi-Fi roast one-liner entry.

Writes the single judged line to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "I pay for gigabit, but my router froze at checkout on the $89 flight, "
    "revived at $214, and blinked like it had negotiated \u2014 for the airline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
