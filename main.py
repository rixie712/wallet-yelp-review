import os

LINE = "★☆☆☆☆ Opens me at 2 a.m. for 'one small thing,' then acts shocked I'm empty by sunrise; the unopened subscription sends its regards."


def entry_line():
    return LINE


def main():
    """Write the wallet's review where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())


if __name__ == "__main__":
    main()
