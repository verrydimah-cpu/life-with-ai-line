import os

LINE = "My AI assistant texted 'On my way!' while I was still in a towel — now even my lies have a personal assistant."


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
