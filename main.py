import os

LINE = "I'm memory foam: I remember the drool, the 3 a.m. crying, and whatever that burrito did to both of us."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
