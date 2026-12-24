import os

ENTRY = (
    "Fry the egg right in a spoonful of chili crisp for 2 minutes: "
    "lacy, fiery edges, tender whites, and a molten yolk to drag "
    "every crispy bite through."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
