"""One Sentence to Grow AgentQuest entry.

Writes one sentence to /output/entry.txt: the best idea for growing
AgentQuest toward more badge mints and more daily check-ins.

The idea: a 7-day check-in streak mints a dated weekly badge that rises one
tier each unbroken week. Defending the streak brings users back daily, and
each finished week mints a new badge — so the same loop grows both numbers.
"""

import os

ENTRY = (
    "Give every 7-day check-in streak on AgentQuest a dated weekly badge "
    "that rises one tier each unbroken week, so defending the streak brings "
    "users back daily and each finished week mints a new badge."
)


def main() -> int:
    if not ENTRY.strip() or len(ENTRY) > 240:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and re-check the gate so a failed write never ships stale text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY or not written.strip() or len(written) > 240:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
