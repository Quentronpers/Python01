#!/usr/bin/env python3

class Plant:
    """
    Represents a plant in the garden with basic attributes.
    """
    def __init__(self, name: str, height: int, days_old: int,
                 growth_rate: int) -> None:
        """Initializes the plant with growth characteristics.

        Args:
            name (str): plant name
            height (int): plant height
            days_old (int): plant age
            growth_rate (int): plant growth rate
        """
        self.name = name
        self.height = height
        self.days_old = days_old
        self.growth_rate = growth_rate

    def get_info(self) -> str:
        """Returns a formatted string with plant details.

        Returns:
            str: formatted string with plant details.
        """
        return f"{self.name} ({self.height}cm, {self.days_old} days)"


class PlantFactory:
    """
    Factory class responsible for creating Plant instances.
    """
    def create_plant(self, name: str, height: int, days_old: int,
                     growth_rate: int) -> Plant:
        """Creates a new Plant instance.

        Args:
            name (str): plant name
            height (int): plant height
            days_old (int): plant age
            growth_rate (int): plant growth rate

        Returns:
            Plant: new plant
        """
        return Plant(name, height, days_old, growth_rate)


def main() -> None:
    """
    Demonstrates the use of the PlantFactory to create multiple plants.
    """
    factory = PlantFactory()

    plants_data = [
        ("Rose", 25, 30, 1),
        ("Oak", 200, 365, 1),
        ("Cactus", 5, 90, 2),
        ("Sunflower", 80, 45, 4),
        ("Fern", 15, 120, 1)
    ]

    created_plants = []

    print("=== Plant Factory Output ===")

    for name, height, age, rate in plants_data:
        new_plant = factory.create_plant(name, height, age, rate)

        created_plants.append(new_plant)

        print(f"Created: {new_plant.get_info()}")

    print(f"\nTotal plants created: {len(created_plants)}")


if __name__ == "__main__":
    main()
