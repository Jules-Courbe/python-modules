#!/usr/bin/env python3

class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._height = round(height)
            print(f"Height updated: {self._height}")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age}")

    def show(self) -> None:
        message = f"Created: {self.name}: {self._height:.1f}cm,"
        print(message + f" {self._age} days old\n")


def main(string: str) -> None:
    print("=== Garden Security System ===")
    Rose = Plant(string, 15, 10)
    Rose.show()
    Rose.set_height(25)
    Rose.set_age(30)
    print()
    Rose.set_height(-5)
    Rose.set_age(-4)
    print()
    message = f"Current state: Rose: {Rose.get_height()}cm, "
    print(message + f"{Rose.get_age()} days old")


if __name__ == "__main__":
    main("Rose")
