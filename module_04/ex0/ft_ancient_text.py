#!/usr/bin/env  python3

import sys
import typing


def archive_reader() -> None:
    f: typing.IO[str] = open(sys.argv[1], "r")
    content: str = f.read()
    print("---\n")
    print(content)
    print("---")
    print(f"File '{sys.argv[1]}' closed.")
    f.close()


def new_file() -> None:
    f: typing.IO[str] = open("new_file", "x")
    f.write("#")
    f.close()


def main() -> None:
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery ===")
    try:
        print(f"Accessing file '{sys.argv[1]}'")
        archive_reader()
    except (FileNotFoundError, PermissionError) as error:
        print(f"Error opening file '{sys.argv[1]}':", error)
        return
    new_file()


if __name__ == "__main__":
    main()
