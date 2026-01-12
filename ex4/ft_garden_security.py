#!/usr/bin/env python3

class SecurePlant:

    MAX_AGE = 29200000
    MAX_HEIGHT = 30000

    def __init__(self, name="Unknown", height=0, days_old=0):
        self._name = name
        self._height = height
        self._days_old = days_old

    def set_name(self, input_name):
        self._name = input_name
        print(f"Plant created: {self._name}")

    def set_age(self, input_days_old):
        if 0 < input_days_old < self.MAX_AGE:
            self._days_old = input_days_old
            print(f"Age updated for {self.get_name()} : "
                  f"{self._days_old} Days old [OK]")
        else:
            print(f"Impossible age for {self.get_name()} ! Attempted = "
                  f"{input_days_old} [KO]")
            print("Security : age out of bound")

    def set_height(self, input_height):
        if 0 < input_height < self.MAX_HEIGHT:
            self._height = input_height
            print(f"Height updated for {self.get_name()} : "
                  f"{self._height} Days old [OK]")
        else:
            print(f"Impossible height for {self.get_name()} ! Attempted = "
                  f"{input_height} [KO]")
            print("Security : height out of bound")

    def get_info(self):
        return f"Current plant: {self.get_name()} ({self.get_height()},"\
                 f" {self.get_age()})"

    def get_name(self):
        return f"{self._name}"

    def get_age(self):
        return f"{self._days_old} days"

    def get_height(self):
        return f"{self._height}cm"


def main():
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
