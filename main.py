"""The pillow's alibi, for a make.fun bounty."""
import os

ENTRY = 'I plead softness, not guilt: he snoozed three alarms, then blamed the one witness in bed without hands.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
