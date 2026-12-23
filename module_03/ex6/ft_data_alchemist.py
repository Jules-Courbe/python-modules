#!/usr/bin/env  python3

import random


def main() -> None:
    print("=== Game Data Alchemist ===")
    score: dict[str, int] | set[type] = {str, int}
    high: dict[str, int] | set[type] = {str, int}
    dico: list[str] = ["Alice", "bob", "Charlie", "dylan", "Emma", "jhon",
                       "kevin", "Liam", "Gregory"]
    print("Initial list of players:", dico)
    capital: list[str] = [name.capitalize() for name in dico]
    print("New list with all names capitalized:", capital)
    only_capital: list[str] = [name for name in dico if name ==
                               name.capitalize()]
    print("New list of capitalized names only:", only_capital)
    score = {name: random.randint(0, 1000) for name in dico}
    print(score)
    average: float = sum(score.values()) / len(score)
    print(f"Score average is {average:.2f}")
    high = {key: value for key, value in score.items() if value > average}
    print("High scores:", high)


if __name__ == "__main__":
    main()
