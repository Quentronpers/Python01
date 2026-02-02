#!/usr/bin/env python3

class Plant:
    """
    Represents a plant with basic attributes: name, height, and age.
    """
    def __init__(self, name: str, height: int, age: int) -> None:
        """Initializes a new Plant instance.

        Args:
            name (str): plant name
            height (int): plant height
            age (int): plant age
        """
        self.name = name
        self.height = height
        self.age = age


def main() -> None:
    """
    Creates and displays information for multiple plants.
    """
    rose = Plant(name="Rose", height=25, age=30)
    sunflower = Plant(name="Sunflower", height=80, age=45)
    cactus = Plant(name="Cactus", height=15, age=120)
    print("=== Garden Plant Registry ===")
    print(f"{rose.name}: {rose.height}cm, {rose.age} days old")
    print(f"{sunflower.name}: {sunflower.height}cm, {sunflower.age} days old")
    print(f"{cactus.name}: {cactus.height}cm, {cactus.age} days old")


if __name__ == "__main__":
    main()
