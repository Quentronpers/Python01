#!/usr/bin/env python3

class Plant:
    MAX_HEIGHT = 5000

    def __init__(self, name="Unknown", height=0):
        self._name = name
        self._height = height
        self._growth_tracker = 0

    def grow(self, cm):
        if self._height + cm < self.MAX_HEIGHT:
            self._height += cm
            self._growth_tracker += cm
            print(f"{self._name} grew {cm}cm")

    def get_details(self):
        return f"{self._height}cm"

    def get_name(self):
        return self._name


class FloweringPlant(Plant):
    def __init__(self, name="Unknown", height=0, color="Unknown",
                 blooming=False):
        super().__init__(name, height)
        self._color = color
        self._blooming = blooming

    def get_details(self):
        state = "blooming" if self._blooming else "dormant"
        return f"{super().get_details()}, {self._color} flowers ({state})"


class PrizeFlower(FloweringPlant):
    def __init__(self, name="Unknown", height=0, color="Unknown",
                 blooming=False, points=0):
        super().__init__(name, height, color, blooming)
        self._points = points

    def get_details(self):
        return f"{super().get_details()}, Prize points: {self._points}"

    def get_points(self):
        return self._points


class GardenManager:

    _total_gardens = 0

    class GardenStats:
        """Helper nested class for calculating statistics"""
        def __init__(self):
            pass

        def get_plant_types_count(self, plants):
            regular = 0
            flowering = 0
            prize = 0

            for p in plants:
                if isinstance(p, PrizeFlower):
                    prize += 1
                elif isinstance(p, FloweringPlant):
                    flowering += 1
                elif isinstance(p, Plant):
                    regular += 1
            return f"Plant types: {regular} regular, {flowering} flowering,"\
                   f"{prize} prize flowers"

        def get_total_growth(self, plants):
            total = sum(p._growth_tracker for p in plants)
            return f"Plants added: {len(plants)}, Total growth: {total}cm"

    def __init__(self, owner_name):
        self._owner = owner_name
        self._plants = []
        self._stats = self.GardenStats()
        GardenManager._total_gardens += 1

    def add_plant(self, plant_obj):
        self._plants.append(plant_obj)
        print(f"Added {plant_obj.get_name()} to {self._owner}'s garden")

    def help_all_grow(self):
        print(f"{self._owner} is helping all plants grow...")
        for plant in self._plants:
            plant.grow(1)

    def print_report(self):
        print(f"=== {self._owner}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self._plants:
            print(f"- {plant.get_name()}: {plant.get_details()}")
        print("")
        print(self._stats.get_total_growth(self._plants),)
        print(self._stats.get_plant_types_count(self._plants), "")

    @classmethod
    def create_garden_network(cls):
        return f"Total gardens managed: {cls._total_gardens}"

    @staticmethod
    def validate_height(height):
        return 0 < height < Plant.MAX_HEIGHT

    @staticmethod
    def calculate_score(height, is_flowering=False, is_prize=False):
        score = height
        if is_prize:
            score += 30
        elif is_flowering:
            score += 10
        return score


def main():
    print("=== Garden Management System Demo ===\n")

    alice_garden = GardenManager("Alice")

    p1 = Plant("Oak Tree", 100)
    p2 = FloweringPlant("Rose", 25, "red", blooming=True)
    p3 = PrizeFlower("Sunflower", 50, "yellow", blooming=True, points=10)

    alice_garden.add_plant(p1)
    alice_garden.add_plant(p2)
    alice_garden.add_plant(p3)
    print("")

    alice_garden.help_all_grow()
    print("")

    alice_garden.print_report()
    print("")

    print(f"Height validation test: {GardenManager.validate_height(150)}")

    alice_score = (GardenManager.calculate_score(101, False, False) +
                   GardenManager.calculate_score(26, True, False) +
                   GardenManager.calculate_score(51, False, True))

    bob_score = GardenManager.calculate_score(92, False, False)

    print(f"Garden scores - Alice: {alice_score}, Bob: {bob_score}")

    print(GardenManager.create_garden_network())


if __name__ == "__main__":
    main()
