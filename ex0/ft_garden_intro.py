#!/usr/bin/env python3

def main() -> None:
    """
    Main function to display basic plant information.
    """
    name: str = "Rose"
    height: int = 25
    age: int = 30
    print("=== Welcome to My Garden ===")
    print("Plant:", name)
    print(f"Height: {height}cm")
    print("Age:", age, "days\n")
    print("=== End of Program ===")


if __name__ == "__main__":
    main()
