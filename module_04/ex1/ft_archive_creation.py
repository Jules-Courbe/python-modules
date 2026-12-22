#!/usr/bin/env  python3

import sys
import typing


def archive_reader() -> str:
    f: typing.IO[str] = open(sys.argv[1], "r")
    content = f.read()
    print("---\n")
    print(content)
    print("\n---")
    print(f"File '{sys.argv[1]}' closed.\n")
    f.close()
    return content


def transform_data(content: str) -> str:
    print("Transform data:")
    print("---\n")
    new_content: str = ""
    for lettre in content:
        if lettre == '\n' or lettre == '\0':
            new_content += '#'
        new_content += lettre
    new_content += '#'
    print(new_content)
    print("\n---\n")
    return new_content


def save_data(new_content: str) -> None:
    try:
        name: str = input("Enter new file name (or empty): ")
        f = open(name, "w")
        f.write(new_content)
        f.close
        print(f"Saving data to '{name}'")
        print(f"Data saved in file '{name}'")
    except FileNotFoundError:
        print("Not saving data.")
        return


def read(content: str):
    f = open(content, "r")
    content = f.read()
    print(content)


def main() -> None:
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    try:
        print(f"Accessing file '{sys.argv[1]}'")
        content = archive_reader()
    except (FileNotFoundError, PermissionError) as error:
        print(f"Error opening file '{sys.argv[1]}':", error)
        return
    new_content: str = transform_data(content)
    save_data(new_content)


if __name__ == "__main__":
    main()
