#!/usr/bin/env  python3

import sys


def parser(dico: dict[str, int]) -> None:
    for i in range(1, len(sys.argv)):
        quant: str = ""
        item: str = ""
        quantity: int = 0
        position: int = 0
        if ":" not in sys.argv[i]:
            print(f"Error - invalid parameter '{sys.argv[i]}'")
            continue
        else:
            for lettre in sys.argv[i]:
                if position == 0 and lettre != ':':
                    item += lettre
                if lettre == ":":
                    position = 1
                    continue
                if position == 1:
                    quant += lettre
        try:
            quantity = int(quant)
        except ValueError as error:
            print(f"Quantity error for 'key': {error}")
            continue
        if item in dico:
            print(f"Redundant item {item} - discarding")
        else:
            dico[item] = quantity


def show(dico: dict[str, int]) -> None:
    print("Got inventory:", dico)
    print("Item list:", end='')
    print(list(dico))
    print(f"Total quantity of the {len(dico)} items:", sum(dico.values()))
    for i in dico.keys():
        x = dico[i] / sum(dico.values()) * 100
        print(f"Item {i} represents {x:.1f}")
    print("Item most abundant: potion with quantity", max(dico.values()))
    print("Item least abundant: sword with quantity", min(dico.values()))


def update_dico(dico: dict[str, int]) -> None:
    dico.update({"magic_item": 1})
    print("Updated inventory:", dico)


def main() -> None:
    print("=== Inventory System Analysis ===")
    dico: dict = {}
    parser(dico)
    show(dico)
    update_dico(dico)


if __name__ == "__main__":
    main()
