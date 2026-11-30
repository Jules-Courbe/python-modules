#!/usr/bin/env python3

class plante:

    def __init__(self, name, height, age):
        self.name = name.capitalize()
        self.height = height
        self.age = age

    @staticmethod
    def check_age(age):
        if (age >= 365):
            print(f"Is {age} days more than a year? -> True")
        else:
            print(f"Is {age} days more than a year? -> False")

    def set_height(self, height):
        self.height = height.round()
        if height < 0:
            self.height = 0
            print("{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            print(f"Height updated: {self.height}")

    def set_age(self, age):
        self.age = age
        if self.age < 0:
            self.age = 0
            print(f"{self.name}: Error, height can't be negative")
            print("Age update rejected")
        else:
            print(f"Age updated: {self.age}")

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


class flower(plante):
    def __init__(self, name, age, height, color):
        super().__init__(name, height, age)
        self.color = color
        self.count_grow = 0
        self.count_age = 0
        self.count_show = 0

    def bloom(self, height, age, color):
        self.count_grow += 1
        self.height = height
        self.age = age
        print("[asking the rose to bloom]")
        super().show()
        print("Rose has not bloomed yet")

    def show(self):
        print(f"=== {self.__class__.__name__}")
        self.count_show += 1
        super().show()
        print(f"Color: {self.color} Rose has not bloomed yet")

    def stats(self):
        print(f"Stats: {self.count_grow} grow, {self.count_age} age, {self.count_show} show")


class tree(plante):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.count_grow = 0
        self.count_age = 0
        self.count_show = 0
        self.shade = 0
        self.trunk_diameter = trunk_diameter

    def produce_shade(self, height, trunk_diameter):
        print("[asking the oak to produce shade]")
        message = f"Tree Oak now produces a shade of {self.height}"
        message += f"long and {self.trunk_diameter}cm wide."
        print(message)

    def show(self,):
        print(f"=== {self.__class__.__name__}")
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def stats(self):
        print(f"Stats: {self.count_grow} grow, {self.count_age} age, {self.count_show} show, {self.shade} shade")


class seed(plante):
    def __init__(self, name, height, age, harvest_season):
        super().__init__(name, height, age)
        self.count_grow = 0
        self.count_age = 0
        self.count_show = 0
        self.harvest_season = harvest_season.capitalize()
        self.nutritional_value = 0

    def grow(self, age, height, nutritional_value):
        self.age = age
        self.height = height
        self.nutritional_value = nutritional_value
        print(f"[make tomato grow and age for {self.age} days]")
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def show(self, nutritional_value):
        print(f"=== {self.__class__.__name__}")
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

    def stats(self):
        print(f"Stats: {self.grow} grow, {self.age} age, {self.count_show} show")


class unknown_plant(plante):
    def __init__(self, height, age):
        name = "unknown plant"
        self.count_grow = 0
        self.count_age = 0
        self.count_show = 0      
        super().__init__(name, height, age)

    def show(self):
        self.count_show += 1
        print(f"=== {self.__class__.__name__}")
        super().show()

    def stats(self):
        print(f"Stats: {self.count_grow} grow, {self.count_age} age, {self.count_show} show")


def main(name_flower: str, name_tree: str, name_vegetable: str):
    print("=== Garden Plant Types ===")
    print("=== Check year-old")
    plante.check_age(30)
    plante.check_age(400)
    print()
    Rose = flower(name_flower, 15, 10, "red")
    Rose.show()
    Rose.stats()
    Rose.bloom(15, 10, "red")
    Rose.stats()
    oak = tree(name_tree, 15000, 150, 25)
    oak.show()
    oak.produce_shade(50, 60)
    oak.stats()
    tomato = seed(name_vegetable, 5, 10, "april")
    tomato.show(0)
    tomato.grow(30, 47, 20)
    tomato.stats
    unknown = unknown_plant(0, 0)
    unknown.show()
    unknown.stats()


if __name__ == "__main__":
    main("rose", "oak", "tomato")
