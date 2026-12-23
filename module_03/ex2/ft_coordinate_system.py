#!/usr/bin/env  python3

import math


def calcul(x1: float, x2: float, y1: float,
           y2: float, z1: float, z2: float) -> None | float:
    res: float = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    return round(res, 4)


def parser(pos: str) -> tuple[float, float, float] | None:
    position: list[float] = []
    string_tmp: str = ""
    count: int = 0
    for char in pos:
        if char == ',':
            try:
                position = position + [float(string_tmp)]
                string_tmp = ""
                count += 1
            except ValueError:
                message = f"Error on parameter '{string_tmp}':"
                message += "could not convert string to float: 'abc'"
                print(message)
                return None
        elif char not in "0123456789+-,. ":
            print("Invalid syntax")
            return None
        elif char != ' ':
            string_tmp += char
    try:
        position = position + [float(string_tmp)]
        string_tmp = ""
        count += 1
    except ValueError:
        message = f"Error on parameter '{string_tmp}':"
        message += f"could not convert string to float: '{string_tmp}'"
        print(message)
        return None
    if count != 3:
        print("Invalid syntax")
        return None
    return (position[0], position[1], position[2])


def applicate_formula(pos: tuple) -> None:
    print(f"Got a first tuple: {pos}")
    print(f"It includes: X={pos[0]}, Y={pos[1]}, Z={pos[2]}")
    print("Distance to center:", calcul(pos[0], 0, pos[1], 0, pos[2], 0))


def applicatate_multiple_coordinate(pos1: tuple, pos2: tuple) -> None:
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    print("Distance between the 2 sets of coordinates:",
          calcul(pos1[0], pos2[0], pos1[1], pos2[1], pos1[2], pos2[2]))


def get_player_pos() -> tuple[float, float, float]:
    while True:
        pos = input("Enter new coordinates as floats in format 'x,y,z':")
        res = parser(pos)
        if res is not None:
            return res


def main() -> None:
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinatess")
    pos1: tuple = get_player_pos()
    applicate_formula(pos1)
    print("Get a second set of coordinates")
    pos2: tuple = get_player_pos()
    applicatate_multiple_coordinate(pos1, pos2)


if __name__ == "__main__":
    main()
