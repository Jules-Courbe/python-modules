#!/usr/bin/env  python3

class PlantError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def is_capitalize(string: str) -> bool:
    return string[0].isupper() and string[1:].islower()


def test_watering_system(plant: list) -> None:
    print("Opening watering system")
    for _ in plant:
        water_plant(_)


def water_plant(plant_name: str) -> None:
    if is_capitalize(plant_name):
        print(f"Watering {plant_name}: [OK]")
    else:
        try:
            message = "Caught PlantError: Invalid plant name to water: '"
            message += f"{plant_name}'\n .. ending tests and returning to main"
            raise PlantError(message)
        except PlantError as error:
            print(error)


def main() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing valide plants...")
    test_watering_system({"Tomato", "Lettuce", "Carrots"})
    print("Closing watering system\n")
    print("Testing valide plants...")
    test_watering_system({"Tomato", "lettuce"})
    print("Closing watering system\n")
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
