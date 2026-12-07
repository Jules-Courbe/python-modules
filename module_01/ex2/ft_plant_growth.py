#!/usr/bin/env python3

class Plant:

    def __init__(self, name: str, height: float, age: float) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self) -> None:
        self.height += 0.8
        self.age += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


def main() -> None:
    print("=== Garden Plant Growth ===")
    Rose = Plant("Rose", 25, 30)
    grow_initial = Rose.height
    for i in range(1, 8):
        if i <= 7:
            print(f"=== Day {i} ===")
            Rose.grow()
            Rose.show()
    grow_final = Rose.height
    grow = round(grow_final - grow_initial, 1)
    print(f"Growth this week: {grow:.1f}")


if __name__ == "__main__":
    main()
