#!/usr/bin/env  python3

import math


def parser(pos: str) -> tuple[float, float, float] | None:
    position: list[float] = []
    for i in pos:
        if i not in "0123456789+-,. ":
            print("Invalid syntax")
            return None
        
    

    #return (1, 2, 3)
def calcul(x1: float, x2: float, y1: float, y2: float, z1: float, z2: float) -> None:
    math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)


def get_player_pos() -> int | tuple[str, None]:
    while True:
        pos = input("Enter new coordinates as floats in format 'x,y,z':")
        res = parser(pos)
        if res is not None:
            return res


def main() -> None:
    get_player_pos()


if __name__ == "__main__":
    main()
