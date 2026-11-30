"""Funniest robot vacuum dating bio, one line."""

import os


def bio():
    traits = [
        "I suck,",
        "I bump into walls,",
        "and I always come back to base.",
    ]
    # the hook turns a flaw list into a selling point
    hook = "Swipe right if you want a partner who literally cleans up after you."
    return " ".join(traits) + " " + hook


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(bio() + "\n")


if __name__ == "__main__":
    main()
