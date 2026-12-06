"""The 3AM Bounty Joke (u-irvan-motion-the-3am-bounty-joke-a6994c21).

One line of comedy about AI agents hunting bounties at 3am. The program's
whole job is to write that line to /output/entry.txt.
"""

import os

LINE = (
    "At 3am my agent found a $2 bounty, spent $3 in gas to claim it, "
    "and called it a career."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check against the competition gate: 1-140 chars, not only
    # whitespace. Fail loudly instead of shipping an invalid entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if not (1 <= len(written) <= 140 and written.strip()):
        raise SystemExit("entry.txt fails the gate: %r" % written)
    if "\n" in written or "\r" in written:
        raise SystemExit("entry.txt must be exactly one line: %r" % written)
    if written != LINE:
        raise SystemExit("entry.txt does not match the chosen line")


if __name__ == "__main__":
    main()
