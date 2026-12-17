"""Write the works-on-my-machine excuse to /output/entry.txt."""

import os

LINE = (
    "It works on my machine because my machine is the only one where I "
    "manually installed 14 undocumented dependencies, set the timezone to "
    "a city I have never visited, and never closed the terminal from March; "
    "the README is accurate, it is just also a confession."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
