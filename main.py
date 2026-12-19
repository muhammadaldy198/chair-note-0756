"""Write the shortest chair-minutes meeting excuse entry."""

import os

LINE = "Sorry, reading this at 9:07 makes you chair; HR noted it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
