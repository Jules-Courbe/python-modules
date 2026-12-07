#!/usr/bin/env python3

class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.count_age = 0
        self.count_show = 0
        self.count_grow = 0
        self.count_shade = 0

    @staticmethod
    def check_age(age: int) -> None:
        if (age >= 365):
            print(f"Is {age} days more than a year? -> True")
        else:
            print(f"Is {age} days more than a year? -> False")

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    def stats(instance: Plant, shade: int) -> None:
        print(f"[statistics for {instance.name}]")
        if shade == 1:
            message = f"Stats: {instance.count_grow} grow,"
            message += f" {instance.count_age} {instance.count_show} "
            message += f"show\n {instance.count_shade} shade"
            print(message)
        else:
            message = f"Stats: {instance.count_grow} grow, "
            message += f"{instance.count_age} age, {instance.count_show} show"
            print(message)

    @classmethod
    def create_anonymous(cls) -> "Plant":
        anonymous = cls("anonymous", 0, 0)
        return (anonymous)


class flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.count_age = 0
        self.count_show = 0
        self.count_grow = 0

    def grow(self, height: float, age: int) -> None:
        self.count_grow += 1
        self.height = height
        self.age = age
        print("[asking the rose to grow and bloom]")

    def show(self) -> None:
        self.count_show += 1
        super().show()
        if self.count_grow < 1:
            print(f" Color: {self.color}\n Rose has not bloomed yet")
        else:
            print(f" Color: {self.color}\n Rose is blooming beautifully!")


class tree(Plant):
    def __init__(self, name: str, height: float, age: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = 0
        self.count_grow = 0
        self.count_age = 0
        self.count_show = 0
        self.shade = 0

    def produce_shade(self, height: float, trunk_diameter: float) -> None:
        self.shade += 1
        print("[asking the oak to produce shade]")
        message = f"Tree Oak now produces a shade of {float(self.height)}cm "
        message += f"long and {self.trunk_diameter}cm wide."
        print(message)

    def show(self) -> None:
        self.count_show += 1
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class seed(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.seed = 0
        self.count_age = 0
        self.count_show = 0
        self.count_grow = 0

    def grow(self, height: float, age: int, seed: int) -> None:
        self.count_grow += 1
        self.count_age += 1
        self.age = age
        self.seed = seed
        self.height = height
        print(f"[make {self.name} grow, age and bloom]")

    def show(self) -> None:
        self.count_show += 1
        super().show()
        print(f"Seeds: {self.seed}")
        if self.count_grow < 1:
            print(f" Color: {self.color}\n {self.name} has not bloomed yet")
        else:
            message = f" Color: {self.color}\n {self.name} is blooming"
            print(message + " beautifully!")


def main(name_flower: str, name_tree: str, name_vegetable: str) -> None:
    print("=== Garden Plant Types ===")
    print("=== Check year-old")
    Plant.check_age(30)
    Plant.check_age(400)
    print("\n=== Flower")
    rose = flower(name_flower, 15, 10, "red")
    rose.show()
    rose.grow(23, 10)
    rose.show()
    rose.stats(0)
    print("\n=== Tree")
    oak = tree(name_tree, 200, 365)
    oak.show()
    oak.stats(1)
    oak.produce_shade(50, 60)
    oak.stats(1)
    print("\n=== Seed")
    sunflower = seed(name_vegetable, 80, 45, "yellow")
    sunflower.show()
    sunflower.grow(110, 65, 42)
    sunflower.show()
    sunflower.stats(0)
    print("\n=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    unknown.stats(0)


if __name__ == "__main__":
    main("rose", "oak", "sunflower")
