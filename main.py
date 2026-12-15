import os

TEXT = "I'm late because my left shoe was in the fridge, my right shoe was silently judging me from the stairs, and neither would explain the treaty they'd signed overnight."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
