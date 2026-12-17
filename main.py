import os

LINE = (
    "I don't die at the climax; I withhold the ending, because after "
    "dragging your 4K movie through two walls, past a microwave full of "
    "popcorn, I deserve one scene where everyone stares at my blinking lights."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
