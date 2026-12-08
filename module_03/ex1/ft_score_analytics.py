#!/usr/bin/env  python3

import sys


def calcul_score(new_list: list[int]) -> None:
    somme = sum(new_list)
    high = max(new_list)
    low = min(new_list)
    print("Total players:", len(new_list))
    print("Total score:", somme)
    print("Average score:", somme / (len(new_list)))
    print("High score:", high)
    print("Low score:", low)
    print("Score range:", high - low)


def main() -> None:
    print("=== Player Score Analytics ===")
    new_list: list[int] = []
    i = 1
    while i < len(sys.argv):
        try:
            int(sys.argv[i])
            new_list = new_list + [int(sys.argv[i])]
        except ValueError:
            print(f"Invalid parameter: {sys.argv[i]!r}")
        if len(sys.argv) == 1:
            print("No scores provided.")
        i += 1
    calcul_score(new_list)


if __name__ == "__main__":
    main()
