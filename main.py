import os

LINE = "sarah pls don't tell mom I dropped out last month, I still take the bus to campus every morning so she thinks I'm in class"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
