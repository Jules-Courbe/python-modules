#!/usr/bin/env	python3

class Plant:

    def __init__(self, name: str, height: float, age: float) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self) -> None:
        self.height += 0.8
        self.age += 1

    def show(self) -> None:
        print(f"Created: {self.name}: {self.height:.1f}cm, {self.age} old")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    Rose = Plant("Rose", 25, 30)
    Tulipe = Plant("Tulipe", 36, 45)
    Oak = Plant("Oak", 1500, 14600)
    Fern = Plant("Ferne", 20, 23)
    Sunflower = Plant("Sunflower", 75, 36)
    Rose.show()
    Tulipe.show()
    Oak.show()
    Fern.show()
    Sunflower.show()
