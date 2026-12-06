import os

# One line, max 140 chars, in the voice of the last slice left in the box.
LINE = "There's a grease puddle under me, my cheese peels off in one cold sheet, and now I'm 'too much' — an hour ago you fought over me."
assert len(LINE) <= 140, len(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
