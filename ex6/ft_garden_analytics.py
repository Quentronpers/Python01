#!/usr/bin/env python3

class Plant:
    """
    Base plant class with growth tracking.
    """    
    MAX_HEIGHT = 5000

    def __init__(self, name: str="Unknown", height: int=0) -> None:
        """Initializes a plant.

        Args:
            name (str, optional): Name of the plant. Defaults to "Unknown".
            height (int, optional): Height of the plant in cm. Defaults to 0.
        """        
        self._name = name
        self._height = height
        self._growth_tracker = 0

    def grow(self, cm: int)-> None:
        """Grows the plant by a given number of centimeters.

        Args:
            cm (int): The number of centimeters to grow the plant.
        """        
        if self._height + cm < self.MAX_HEIGHT:
            self._height += cm
            self._growth_tracker += cm
            print(f"{self._name} grew {cm}cm")

    def get_details(self) -> str:
        """Returns the current height of the plant.

        Returns:
            str: The height of the plant in centimeters.
        """        
        return f"{self._height}cm"

    def get_name(self) -> str:
        """Returns the name of the plant.

        Returns:
            str: The name of the plant.
        """        
        return self._name


class FloweringPlant(Plant):
    """
    Represents a flowering plant, inheriting from Plant.
    """    
    def __init__(self, name: str="Unknown", height: int=0, color: str="Unknown",
                 blooming: bool=False):
        """
        Initializes a flowering plant.

        Args:
            blooming (bool, optional): is the plant blooming. Defaults to False.
        """        
        super().__init__(name, height)
        self._color = color
        self._blooming = blooming

    def get_details(self) -> str:
        """Returns details including flowering state.

        Returns:
            str: The details of the flowering plant.
        """        
        state = "blooming" if self._blooming else "dormant"
        return f"{super().get_details()}, {self._color} flowers ({state})"


class PrizeFlower(FloweringPlant):
    """
    A flowering plant that wins prize points.
    """    
    def __init__(self, name: str="Unknown", height: int=0, color: str="Unknown",
                 blooming: bool=False, points: int=0) -> None:
        super().__init__(name, height, color, blooming)
        self._points = points

    def get_details(self)-> str:
        """Returns the details of the prize flower.

        Returns:
            str: The details of the prize flower.
        """        
        return f"{super().get_details()}, Prize points: {self._points}"

    def get_points(self) -> int:
        """Returns the points of the prize flower.

        Returns:
            int: The points of the prize flower.
        """        
        return self._points


class GardenManager:
    """
    Manages garden statistics and reports.
    """
    _total_gardens = 0

    class GardenStats:
        """
        Nested helper class for calculating garden statistics.
        """        
        def __init__(self) -> None:
            """
            Initializes the garden statistics helper.
            """                 
            pass

        def get_plant_types_count(self, plants: list) -> str:
            """Returns a string with counts of each plant type.

            Args:
                plants (list): The list of plant objects.

            Returns:
                str: A string with counts of each plant type.
            """            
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
            return f"Plant types: {regular} regular, {flowering} flowering, "\
                   f"{prize} prize flowers"

        def get_total_growth(self, plants: list) -> str:
            """Returns a string with the total growth of all plants.

            Args:
                plants (list): The list of plant objects.

            Returns:
                str: A string with the total growth of all plants.
            """            
            total = sum(p._growth_tracker for p in plants)
            return f"Plants added: {len(plants)}, Total growth: {total}cm"

    def __init__(self, owner_name: str) -> None:
        """Initializes a garden manager.

        Args:
            owner_name (str): The name of the garden owner.
        """        
        self._owner = owner_name
        self._plants = []
        self._stats = self.GardenStats()
        GardenManager._total_gardens += 1

    def add_plant(self, plant_obj: object) -> None:
        """Adds a plant object to the garden.

        Args:
            plant_obj (object): The plant object to be added.
        """        
        self._plants.append(plant_obj)
        print(f"Added {plant_obj.get_name()} to {self._owner}'s garden")

    def help_all_grow(self) -> None:
        """
        Helps all plants in the garden grow by 1cm.
        """        
        print(f"{self._owner} is helping all plants grow...")
        for plant in self._plants:
            plant.grow(1)

    def print_report(self) -> None:
        """
        Prints a detailed report of the garden's current state.
        """        
        print(f"=== {self._owner}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self._plants:
            print(f"- {plant.get_name()}: {plant.get_details()}")
        print("")
        print(self._stats.get_total_growth(self._plants),)
        print(self._stats.get_plant_types_count(self._plants), "")

    @classmethod
    def create_garden_network(cls) -> str:
        """Creates a string representation of the total number of gardens managed.

        Returns:
            str: A string with the total number of gardens managed.
        """        
        return f"Total gardens managed: {cls._total_gardens}"

    @staticmethod
    def validate_height(height: int) -> bool:
        """Validates if a given height is within the allowed range.

        Args:
            height (int): The height to validate.

        Returns:
            bool: True if the height is valid, False otherwise.
        """        
        return 0 < height < Plant.MAX_HEIGHT

    @staticmethod
    def calculate_score(height: int, is_flowering: bool=False, is_prize: bool=False) -> int:
        """Calculates a garden score based on plant attributes.

        Args:
            height (int): The height of the plant.
            is_flowering (bool, optional): Whether the plant is flowering. Defaults to False.
            is_prize (bool, optional): Whether the plant is a prize flower. Defaults to False.

        Returns:
            int: The calculated score for the plant.
        """        
        score = height
        if is_prize:
            score += 30
        elif is_flowering:
            score += 10
        return score


def main() -> None:
    """Main demonstration of the Garden Analytics Platform.
    """    
    print("=== Garden Management System Demo ===\n")

    alice_garden = GardenManager("Alice")
    bob_garden = GardenManager("Bob")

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
