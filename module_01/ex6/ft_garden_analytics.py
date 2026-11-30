#!/usr/bin/env python3

class plante:

    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    @staticmethod
    def check_age(age):
        if (age >= 365):
            print(f"Is {age} days more than a year? -> True")
        else:
            print(f"Is {age} days more than a year? -> False")

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    @classmethod
    def create_anonymous(cls):
        name = "Unknown plant"
        height = 0
        age = 0
        cls.count_age = 0
        cls.count_show = 0
        cls.count_grow = 0
        return (cls(name, height, age))


class flower(plante):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.count_age = 0
        self.count_show = 0
        self.count_grow = 0

    def grow(self, height, age):
        self.count_grow += 1
        self.height = height
        self.age = age
        print("[asking the rose to grow and bloom]")

    def show(self):
        self.count_show += 1
        super().show()
        if self.count_grow < 1:
            print(f" Color: {self.color}\n Rose has not bloomed yet")
        else:
            print(f" Color: {self.color}\n Rose is blooming beautifully!")


class tree(plante):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = float(trunk_diameter)
        self.count_grow = 0
        self.count_age = 0
        self.count_show = 0
        self.shade = 0

    def produce_shade(self, height, trunk_diameter):
        self.shade += 1
        print("[asking the oak to produce shade]")
        message = f"Tree Oak now produces a shade of {float(self.height)}cm "
        message += f"long and {self.trunk_diameter}cm wide."
        print(message)

    def show(self,):
        self.count_show += 1
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class seed(plante):
    def __init__(self, name, height, age, color, seed):
        super().__init__(name, height, age)
        self.color = color
        self.seed = seed
        self.count_age = 0
        self.count_show = 0
        self.count_grow = 0

    def grow(self, height, age, seed):
        self.count_grow += 1
        self.count_age += 1
        self.age = age
        self.seed = seed
        self.height = height
        print(f"[make {self.name} grow, age and bloom]")

    def show(self):
        self.count_show += 1
        super().show()
        print(f"Seeds: {self.seed}")
        if self.count_grow < 1:
            print(f" Color: {self.color}\n {self.name} has not bloomed yet")
        else:
            print(f" Color: {self.color}\n {self.name} is blooming beautifully!")


def stats(instance):
    print(f"[statistics for {instance.name}]")
    if instance == tree:
        message = f"Stats: {instance.count_grow} grow, {instance.count_age}"
        message += f"{instance.count_show} show\n {instance.count_shade} shade"
        print(message)
    else:
        message = f"Stats: {instance.count_grow} grow, "
        message += f"{instance.count_age} age, {instance.count_show} show"
        print(message)


def main(name_flower: str, name_tree: str, name_vegetable: str):
    print("=== Garden Plant Types ===")
    print("=== Check year-old")
    plante.check_age(30)
    plante.check_age(400)
    print("\n=== Flower")
    rose = flower(name_flower, 15, 10, "red")
    rose.show()
    stats(rose)
    rose.grow(23, 10)
    rose.show()
    stats(rose)
    print("\n=== Tree")
    oak = tree(name_tree, 200, 365, 5)
    oak.show()
    stats(oak)
    oak.produce_shade(50, 60)
    stats(oak)
    print("\n=== Seed")
    sunflower = seed(name_vegetable, 80, 45, "yellow", 0)
    sunflower.show()
    sunflower.grow(110, 65, 42)
    sunflower.show()
    stats(sunflower)
    print("\n=== Anonymous")
    unknown = plante.create_anonymous()
    unknown.show()
    stats(unknown)


if __name__ == "__main__":
    main("rose", "oak", "sunflower")
