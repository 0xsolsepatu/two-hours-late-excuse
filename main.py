"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a
person fires off to their boss after waking up two hours late.
Deterministic: the same bytes on every run, no network, no input.
"""

import os

MESSAGE = (
    "Sorry boss, just woke up—my alarm and I negotiated snooze like "
    "a hostage situation, and I surrendered two hours. Running in now."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 180, "message must fit the 180-char gate"
    assert len(MESSAGE.split()) <= 25, "message must stay under 25 words"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(MESSAGE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
