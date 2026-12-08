#!/usr/bin/env  python3

import sys


def show_params() -> None:
    print("=== Command Quest ===")
    print("Program name:", sys.argv[0])
    args_received = len(sys.argv) - 1
    if args_received > 0:
        print(f"Arguments received: {args_received}")
        for i in range(len(sys.argv)):
            if i > 0:
                print(f"Argument {i}:", sys.argv[i])
        print("Total arguments:", len(sys.argv))
    else:
        print("No arguments provided!")
        print("Total arguments:", len(sys.argv))


def main() -> None:
    show_params()


if __name__ == "__main__":
    main()
