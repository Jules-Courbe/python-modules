class Plant:

    def __init__(self, name: str, height: float, age: float) -> None:
        self.name = name.capitalize()
        self.height = height
        self.age = age

    def grow(self, height: int, age: int) -> None:
        self.height += 0.8
        self.age += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    rose = Plant("Rose", 25, 30)
    rose.show()
    sunflower = Plant("sunflower", 80, 45)
    sunflower.show()
    cactus = Plant("cactus", 15, 120)
    cactus.show()
