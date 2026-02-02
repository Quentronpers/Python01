#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: int, days_old: int, growth_rate: int) -> None:
        self.name = name
        self.height = height
        self.days_old = days_old
        self.growth_rate = growth_rate

    def grow(self, size: int) -> None:
        self.height += size * self.growth_rate

    def age(self, day: int) -> None:
        self.days_old += day
        self.grow(day)

    def get_info(self) -> str:
        return f"{self.name}: {self.height}cm, {self.days_old} days old"


def main() -> None:
    i = 0
    plants_data = [Plant(name, height, days_old, growth_rate)
                   for name, height, days_old, growth_rate in [
                       ("Rose", 25, 30, 1),
                       ("Oak", 200, 365, 1),
                       ("Cactus", 5, 90, 2),
                       ("Sunflower", 80, 45, 4),
                       ("Fern", 15, 120, 1)
                       ]]
    print("=== Plant Factory Output ===")
    for obj in plants_data:
        print(f"Created: {obj.get_info()}")
        i += 1
    print(f"\nTotal plants created: {i}")


if __name__ == "__main__":
    main()
