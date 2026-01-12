#!/usr/bin/env python3

class plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age


def main():
    rose = plant(name="Rose", height=25, age=30)
    sunflower = plant(name="Sunflower", height=80, age=45)
    cactus = plant(name="Cactus", height=15, age=120)
    print("=== Garden Plant Registry ===")
    print(f"{rose.name}: {rose.height}cm, {rose.age} days old")
    print(f"{sunflower.name}: {sunflower.height}cm, {sunflower.age} days old")
    print(f"{cactus.name}: {cactus.height}cm, {cactus.age} days old")


if __name__ == "__main__":
    main()
