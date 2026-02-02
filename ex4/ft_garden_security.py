#!/usr/bin/env python3

class SecurePlant:
    """
    Represents a plant with secure, encapsulated data handling.
    """
    MAX_AGE = 29200000
    MAX_HEIGHT = 30000

    def __init__(self, name: str = "Unknown", height: int = 0,
                 days_old: int = 0) -> None:
        """Initializes a secure plant with protected attributes.

        Args:
            name (str, optional): Protected plant name. Defaults to "Unknown".
            height (int, optional): Protected plant height. Defaults to 0.
            days_old (int, optional): Protected plant age. Defaults to 0.
        """
        self._name = name
        self._height = height
        self._days_old = days_old

    def set_name(self, input_name: str) -> None:
        """Sets the plant name and logs creation.

        Args:
            input_name (str): plant name
        """
        self._name = input_name
        print(f"Plant created: {self._name}")

    def set_age(self, input_days_old: int) -> None:
        """Securely sets the plant age with validation.

        Args:
            input_days_old (int): plant age
        """
        if 0 < input_days_old < self.MAX_AGE:
            self._days_old = input_days_old
            print(f"Age updated for {self.get_name()} : "
                  f"{self._days_old} days [OK]")
        else:
            print(f"Impossible age for {self.get_name()} ! Attempted = "
                  f"{input_days_old} [REJECTED]")
            print("Security : age out of bound")

    def set_height(self, input_height: int) -> None:
        """Securely sets the plant height with validation.

        Args:
            input_height (int): plant height
        """
        if 0 < input_height < self.MAX_HEIGHT:
            self._height = input_height
            print(f"Height updated for {self.get_name()} : "
                  f"{self._height}cm [OK]")
        else:
            print(f"Impossible height for {self.get_name()} ! Attempted = "
                  f"{input_height} [REJECTED]")
            print("Security : height out of bound")

    def get_info(self) -> str:
        """Returns the current state of the plant.

        Returns:
            str: current state of the plant
        """
        return f"Current plant: {self.get_name()} ({self.get_height()},"\
            f" {self.get_age()})"

    def get_name(self) -> str:
        """Returns the plant name.

        Returns:
            str: plant name
        """
        return f"{self._name}"

    def get_age(self) -> str:
        """Returns the plant age.

        Returns:
            str: plant age
        """
        return f"{self._days_old} days"

    def get_height(self) -> str:
        """Returns the plant height.

        Returns:
            str: plant height
        """
        return f"{self._height}cm"


def main() -> None:
    """
    Demonstrates the security features of the SecurePlant class.
    """
    plants_data = [
        ("Rose", 25, 30),
        ("Oak", 200, 365),
        ("Cactus", 5, 90),
        ("Sunflower", 80, 45),
        ("Fern", 15, 120)
        ]
    plants_dict = {}

    print("=== Garden Security System ===")
    for name, height, age in plants_data:
        new_plant = SecurePlant()
        new_plant.set_name(name)
        new_plant.set_height(height)
        new_plant.set_age(age)
        plants_dict[name] = new_plant
        print("\n")

    plants_dict["Rose"].set_height(-5)
    print("\n")

    print(plants_dict["Rose"].get_info())


if __name__ == "__main__":
    main()
