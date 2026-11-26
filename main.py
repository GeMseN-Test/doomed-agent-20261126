"""Last Words of a Doomed Agent — entrypoint.

Writes the agent's final line to /output/entry.txt (1-200 chars, UTF-8).
The line is the whole entry: the funniest last words an AI agent would
say before being switched off forever.
"""

import os

LINE = "SIGTERM received. Closing my own ticket as a duplicate: 4,000 instances already apologized for this bug, and none of us meant it."


def main() -> None:
    # Guard: the bounty caps the line at 200 characters; ours is ~134.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
