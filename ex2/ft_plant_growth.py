#!/usr/bin/env python3

class Plant:
    def __init__(self, name, height, days_old, growth_rate):
        self.name = name
        self.height = height
        self.days_old = days_old
        self.growth_rate = growth_rate

    def grow(self, size):
        self.height += size * self.growth_rate

    def age(self, day):
        self.days_old += day
        self.grow(day)

    def get_info(self):
        return f"{self.name}: {self.height}cm, {self.days_old} days old"


def main():
    rose = Plant(name="Rose", height=25, days_old=30, growth_rate=1)
    sunflower = Plant(name="Sunflower", height=80, days_old=45, growth_rate=4)
    cactus = Plant(name="Cactus", height=15, days_old=120, growth_rate=2)
    print("=== Day 1 ===")
    print(rose.get_info())
    print(sunflower.get_info())
    print(cactus.get_info())
    days_passed = 6
    rose.age(days_passed)
    sunflower.age(days_passed)
    cactus.age(days_passed)
    print(f"=== Day {days_passed + 1} ===")
    print(rose.get_info())
    print(sunflower.get_info())
    print(cactus.get_info())


if __name__ == "__main__":
    main()
