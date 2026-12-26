import os

TEXT = "3 PM: your empty mug, left on read since 9 AM, begs: refill me, or I'll tell the group chat you're ghosting ceramics."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
