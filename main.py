import os

LINE = (
    "You cc'd 14 people at 11:47pm to ask if I was 'still aligned,' "
    "so yes, I'm aligned horizontally, asleep, with you on mute."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
