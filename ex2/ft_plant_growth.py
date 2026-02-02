#!/usr/bin/env python3

class Plant:
    """
    Represents a plant that can grow and age over time.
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

    def grow(self, size: int) -> None:
        """Increases the plant's height based on growth size and rate.

        Args:
            size (int): number of day the plant grown
        """
        self.height += size * self.growth_rate

    def age(self, day: int) -> None:
        """Ages the plant by a number of days and triggers growth.

        Args:
            day (int): number of day the plant grown
        """
        self.days_old += day
        self.grow(day)

    def get_info(self) -> str:
        """Returns a formatted string of the plant's current status.

        Returns:
            str: formatted string of the plant's current status
        """
        return f"{self.name}: {self.height}cm, {self.days_old} days old"


def main() -> None:
    """
    Simulates plant growth over a period of time.
    """
    rose = Plant(name="Rose", height=25, days_old=30, growth_rate=1)
    print("=== Day 1 ===")
    print(rose.get_info())
    days_passed = 6
    rose.age(days_passed)
    print(f"=== Day {days_passed + 1} ===")
    print(rose.get_info())
    print(f"Growth this week: +{days_passed * rose.growth_rate}cm")


if __name__ == "__main__":
    main()
