import os

# Daily life with an AI assistant, 140 characters at most. Revised:
# the loop is the joke. The assistant nags about water, gets ignored,
# and then gets hired to draft the apology for being ignored. One
# hundred and one characters, one recognisable moment, no padding.
LINE = (
    "My AI assistant now drafts my apologies to my AI assistant for "
    "ignoring its reminders to drink water."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
