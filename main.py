import os

LINE = (
    "Restart required to move the Settings icon 2 pixels: I waited through "
    "lunch, then picked your grant form's last 4 minutes to close all 40 "
    "tabs — including tab 31, your only password."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
