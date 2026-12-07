#!/urs/bin/env  python3

class GardenError(Exception):
    def __str__(self) -> str:
        if not self.args:
            return "Unknown garden error"
        return self.args[0]


class PlantError(GardenError):
    def __str__(self) -> str:
        return " The tomato plant is wilting!"


class WaterError(GardenError):
    def __str__(self) -> str:
        return " Not enough water in the tank!"


def test0() -> None:
    try:
        raise PlantError()
    except PlantError as error:
        print(f"Caught PlantError: {error}")


def test1() -> None:
    try:
        raise WaterError()
    except WaterError as error:
        print(f"Caught WatterError: {error}")


def test2() -> None:
    try:
        raise PlantError()
    except PlantError as error:
        print(f"Caught PlantError: {error}")
    try:
        raise WaterError()
    except WaterError as error:
        print(f"Caught WatterError: {error}")


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing PlantError...")
    test0()
    print()
    print("Testing WaterError...")
    test1()
    print()
    print("Testing catching all garden errors...")
    test2()
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
