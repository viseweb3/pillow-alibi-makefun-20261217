"""The pillow's alibi, for a make.fun bounty.

The pillow pleads its case like a defendant: softness is not guilt, the
alarms were snoozed by someone with hands, and the only witness in the bed
cannot even point. One line, clear pillow voice, unexpected legal framing.
"""
import os

ENTRY = (
    "I plead softness, not guilt: he snoozed three alarms, "
    "then blamed the one witness in bed without hands."
)


def main() -> None:
    # Bounty gate: one line in English, at most 160 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    # Courtroom framing, pillow voice: the defence rests.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
