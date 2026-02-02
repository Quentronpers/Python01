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

    def get_info(self)-> str:
        return f"{self.name}: {self.height}cm, {self.days_old} days old"


def main() -> None:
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
