"""Write one honest excuse for a missed deadline."""

import os

EXCUSE = (
    "Sorry, boss, it's late: I cleared my inbox, helped three colleagues, "
    "and reorganized my desktop, all to avoid the one thing with your name on it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
