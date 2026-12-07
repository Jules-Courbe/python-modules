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


class Flower(Plant):
    def __init__(
            self, name: str, height: float, age: int, color: str
            ) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.count_grow = 0

    def bloom(self, height: float, age: int, color: str) -> None:
        self.count_grow += 1
        self.height = height
        self.age = age
        print("Rose has not bloomed yet")
        print("[asking the rose to bloom]")

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.count_grow > 0:
            print("Rose is blooming beautifully!")


class Tree(Plant):
    def __init__(
            self, name: str, height: float, age: int, trunk_diameter: float
            ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self, height: float, trunk_diameter: float) -> None:
        print("[asking the oak to produce shade]")
        message = f"Tree Oak now produces a shade of {float(self.height)}"
        message += f"cm long and {self.trunk_diameter}cm wide."
        print(message)

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {float(self.trunk_diameter)}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = "April"
        self.nutritional_value = 0

    def grow(
            self, height: float, new_age: int, nutritional_value: int
            ) -> None:
        self.age += new_age
        self.height = height
        self.nutritional_value = nutritional_value
        print(f"[make tomato grow and age for {new_age} days]")

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


def main(name_flower: str, name_tree: str, name_vegetable: str) -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    Rose = Flower(name_flower, 15, 10, "red")
    Rose.show()
    Rose.bloom(15, 10, "red")
    Rose.show()
    print()
    print("=== Tree")
    Oak = Tree(name_tree, 200, 365, 5)
    Oak.show()
    Oak.produce_shade(5, 25)
    print()
    print("=== Vegetable")
    tomato = Vegetable(name_vegetable, 5, 10)
    tomato.show()
    tomato.grow(47, 20, 20)
    tomato.show()


if __name__ == "__main__":
    main("rose", "oak", "tomato")
