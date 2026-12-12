"""Write the Wi-Fi excuse line to /output/entry.txt."""

LINE = (
    "I didn't drop you: your 47 devices staged a coup, "
    "the smart fridge seized power, and now it only streams leftovers."
)


def main():
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
