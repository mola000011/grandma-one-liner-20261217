import os

TEXT = "I told the Wi-Fi it was grounded. It hasn't worked since, and frankly, neither has your father."
# One line, no trailing newline: the sealed scorer counts every character (1-120).


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
