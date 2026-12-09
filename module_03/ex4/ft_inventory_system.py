#!/usr/bin/env  python3

import sys

#pour chaque argument de sys.argv :
#    séparer sur ':'
#    vérifier la syntaxe
#    convertir la quantité en int
#    vérifier le doublon
#    → ajouter au dictionnaire ou afficher l'erreur


def parser() -> None:
    #set_items = {}
    self.count_point
    i = 1
    for arg in sys.argv[i:]:
        if arg not in ":":
            print(f"Error - invalid parameter {arg}")
            break
        for char in sys.argv[i]:
            if char == ':':
                count_point += 1
            if count_point > 1:
                i += 1



#def handle_inventory(item: str, inventory: dict[str][int]) -> None:
#try:
#           inventory[f'{item}']
 #       except KeyError:
  #s          print(f"Error - invalide parameter'{item}'")
        

def main() -> None:
    print("=== Inventory System Analysis ===")
    parser()


if __name__ == "__main__":
    main()
