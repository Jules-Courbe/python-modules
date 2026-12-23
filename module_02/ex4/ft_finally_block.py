#!/usr/bin/env  python3

class PlantError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def is_capitalize(string: str) -> bool:
    return string[0].isupper()


def test_watering_system(plant: list) -> None:
    print("Opening watering system")
    try:
        for _ in plant:
            water_plant(_)
    except PlantError as error:
        print(error)
        return
    finally:
        print("Closing watering system\n")


def water_plant(plant_name: str) -> None:
    if is_capitalize(plant_name):
        print(f"Watering {plant_name}: [OK]")
    else:
        message = "Caught PlantError: Invalid plant name to water: '"
        message += f"{plant_name}'\n .. ending tests and returning to main"
        raise PlantError(message)


def main() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing valide plants...")
    test_watering_system(["Tomato", "Lettuce", "Carrots"])
    print("Testing valide plants...")
    test_watering_system(["Tomato", "lettuce"])
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
