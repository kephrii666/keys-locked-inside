"""Your Keys Locked Themselves Inside entry."""

import os

TEXT = "You patted your coat twice at 8:03, checked your phone at 8:04, and only remembered me when the deadbolt clicked — I didn't lock you out, I just finally stopped following you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
