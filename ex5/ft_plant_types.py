#!/usr/bin/env python3

class Plant:

    MAX_AGE = 29200000
    MAX_HEIGHT = 30000

    def __init__(self, name: str="Unknown", height: int=0, days_old: int=0) -> None:
        self._name = name
        self._height = height
        self._days_old = days_old

    def set_name(self, input_name: str)-> None:
        self._name = input_name
        print(f"Plant created: {self._name}")

    def set_age(self, input_days_old: int)-> None:
        if 0 < input_days_old < self.MAX_AGE:
            self._days_old = input_days_old
            print(f"Age updated for {self.get_name()} : "
                  f"{self._days_old} Days old [OK]")
        else:
            print(f"Impossible age for {self.get_name()} ! Attempted = "
                  f"{input_days_old} [KO]")
            print("Security : age out of bound")

    def set_height(self, input_height: int) -> None:
        if 0 < input_height < self.MAX_HEIGHT:
            self._height = input_height
            print(f"Height updated for {self.get_name()} : "
                  f"{self._height} Days old [OK]")
        else:
            print(f"Impossible height for {self.get_name()} ! Attempted = "
                  f"{input_height} [KO]")
            print("Security : height out of bound")

    def get_global_info(self) -> str:
        return f"{self.get_height()}, {self.get_age()}"

    def get_name(self) -> str:
        return f"{self._name}"

    def get_age(self) -> str:
        return f"{self._days_old} days"

    def get_height(self) -> str:
        return f"{self._height}cm"


class Flower(Plant):
    def __init__(self, name: str="Unknown", height: int=0, days_old: int=0, color: str="Unknown") -> None:
        super().__init__(name, height, days_old)
        self._color = color

    def set_color(self, input_color: str) -> None:
        if isinstance(input_color, str):
            self._color = input_color
            print(f"Color updated for {self.get_name()} : "
                  f"{self._color} Color [OK]")
        else:
            print(f"Impossible color for {self.get_name()} ! Attempted = "
                  f"{input_color} [KO]")
            print("Security : Color must be a string")

    def get_info(self) -> str:
        print(f"{self.get_name()} (Flower) : {self.get_global_info()}, "
              f"{self.get_color()}")
        self.bloom()

    def bloom(self) -> str:
        if self._days_old >= 30:
            print(f"{self.get_name()} is blooming beautifully!")

    def get_color(self) -> str:
        return f"{self._color} color"


class Tree(Plant):

    MAX_TRUNK = 3100

    def __init__(self, name: str="Unknown", height: int=0, days_old: int=0, trunk_diameter: int=0) -> None:
        super().__init__(name, height, days_old)
        self._trunk_diameter = trunk_diameter

    def set_trunk_diameter(self, input_trunk_diameter: int) -> None:
        if 0 < input_trunk_diameter < self.MAX_TRUNK:
            self._trunk_diameter = input_trunk_diameter
            print(f"Trunk diameter updated for {self.get_name()} : "
                  f"{self._trunk_diameter} cm [OK]")
        else:
            print(f"Impossible trunk for {self.get_name()} ! Attempted = "
                  f"{input_trunk_diameter} [KO]")
            print("Security : Trunk diameter out of bound")

    def get_info(self) -> None:
        print(f"{self.get_name()} (Tree) : {self.get_global_info()}, "
              f"{self.get_trunk_diameter()}")
        self.produce_shade()

    def produce_shade(self) -> None:
        print(f"{self.get_name()} provides "
              f"{int(self._height * self._trunk_diameter / 500)} "
              "square meters of shade")

    def get_trunk_diameter(self) -> str:
        return f"{self._trunk_diameter} cm diameter"


class Vegetable(Plant):
    def __init__(self, name: str="Unknown", height: int=0, days_old: int=0,
                 harvest_season: str="Unknown", nutritional_value: str="Unknown") -> None:
        super().__init__(name, height, days_old)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def set_harvest_season(self, input_harvest_season: str) -> None:
        if isinstance(input_harvest_season, str):
            self._harvest_season = input_harvest_season
            print(f"Harvest season updated for {self.get_name()} : "
                  f"{self._harvest_season} [OK]")
        else:
            print(f"Impossible season for {self.get_name()} ! Attempted = "
                  f"{input_harvest_season} [KO]")
            print("Security : Harvest season must be a string")

    def set_nutritional_value(self, input_nutritional_value: str) -> None:
        if isinstance(input_nutritional_value, str):
            self._nutritional_value = input_nutritional_value
            print(f"Nutritional value updated for {self.get_name()} : "
                  f"{self._nutritional_value} [OK]")
        else:
            print(f"Impossible value for {self.get_name()} ! Attempted = "
                  f"{input_nutritional_value} [KO]")
            print("Security : Nutritional value must be a string")

    def get_info(self) -> None:
        print(f"{self.get_name()} (Vegetable) : {self.get_global_info()}, "
              f"{self.get_harvest_season()}")
        print(f"{self.get_name()} {self.get_nutritional_value()}")

    def get_harvest_season(self) -> str:
        return f"Harvest during {self._harvest_season}"

    def get_nutritional_value(self) -> str:
        return f"Contain {self._nutritional_value}"


def main() -> None:
    flower_data = [
        ("Rose", 25, 30, "Red"),
        ("Sunflower", 80, 45, "Yellow"),
        ]

    vegetable_data = [
        ("Cabbage", 25, 30, "Spring", "Iron"),
        ("Sunflower", 80, 45, "Summer", "Omega 3"),
        ]

    tree_data = [
        ("Oak", 200, 365, 10),
        ("Birsh", 1000, 420, 30),
    ]

    plants_dict = {}

    print("=== Garden Plant Types ===")
    for name, height, age, color in flower_data:
        new_plant = Flower()
        new_plant.set_name(name)
        new_plant.set_height(height)
        new_plant.set_age(age)
        new_plant.set_color(color)
        plants_dict[name] = new_plant
        print("\n")

    for name, height, age, harvest_season, nutritional_value in vegetable_data:
        new_plant = Vegetable()
        new_plant.set_name(name)
        new_plant.set_height(height)
        new_plant.set_age(age)
        new_plant.set_harvest_season(harvest_season)
        new_plant.set_nutritional_value(nutritional_value)
        plants_dict[name] = new_plant
        print("\n")

    for name, height, age, trunk_diameter in tree_data:
        new_plant = Tree()
        new_plant.set_name(name)
        new_plant.set_height(height)
        new_plant.set_age(age)
        new_plant.set_trunk_diameter(trunk_diameter)
        plants_dict[name] = new_plant
        print("\n")

    plants_dict["Rose"].get_info()
    print("\n")
    plants_dict["Cabbage"].get_info()
    print("\n")
    plants_dict["Oak"].get_info()


if __name__ == "__main__":
    main()
