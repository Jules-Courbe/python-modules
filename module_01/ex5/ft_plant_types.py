#!/usr/bin/env python3

class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self.age = age

    def set_height(self, height: float) -> None:
        self.height = height
        if height < 0:
            self.height = 0
            print("{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            print(f"Height updated: {self.height}")

    def set_age(self, age: int) -> None:
        self.age = age
        if self.age < 0:
            self.age = 0
            print(f"{self.name}: Error, height can't be negative")
            print("Age update rejected")
        else:
            print(f"Age updated: {self.age}")

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


class flower(Plant):
    def __init__(self, name: str, height: int, age: float, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self, height: float, age: int, color: str) -> None:
        self.height = height
        self.age = age
        print("[asking the rose to bloom]")
        super().show()
        print("Rose has not bloomed yet")

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}\n Rose has not bloomed yet")


class tree(Plant):
    def __init__(self, name: str, height: float, age: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = 5

    def produce_shade(self, height: float, trunk_diameter: float) -> None:
        print("[asking the oak to produce shade]")
        message = f"Tree Oak now produces a shade of {self.height}"
        message += f"long and {self.trunk_diameter}cm wide."
        print(message)

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class vegetable(Plant):
    def __init__(self, name: str, height: float, age: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = "April"
        self.nutritional_value = 0

    def grow(self, age: int, height: float, nutritional_value: int) -> None:
        self.age = age
        self.height = height
        self.nutritional_value = nutritional_value
        print(f"[make tomato grow and age for {self.age} days]")
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def show(self, nutritional_value: int) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


def main(name_flower: str, name_tree: str, name_vegetable: str):
    print("=== Garden Plant Types ===")
    print("=== Flower")
    Rose = flower(name_flower, 15, 10, "red")
    Rose.show()
    Rose.bloom(15, 10, "red")
    Rose.show()
    print()
    print("=== Tree")
    Oak = tree(name_tree, 15000, 150)
    Oak.show()
    Oak.produce_shade(50, 25)
    print()
    print("=== Vegetable")
    tomato = vegetable(name_vegetable, 5, 10)
    tomato.show(0)
    tomato.grow(30, 47, 20)


if __name__ == "__main__":
    main("rose", "oak", "tomato")
