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
        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        name: str = sys.stdin.readline()
        new_name: str = name[0:-1]
        print(f"Saving data to '{new_name}'")
        f = open(new_name, "w")
        f.write(new_content)
        f.close
        print(f"Data saved in file '{new_name}'")
    except PermissionError as error:
        print(f"[STDERR] Error opening file '{new_name}':",
              error, file=sys.stderr)
        print("Data not saved")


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
    except FileNotFoundError as error:
        print(f"[STDERR] Error opening file '{sys.argv[1]}':",
              error, file=sys.stderr)
        return
    new_content: str = transform_data(content)
    save_data(new_content)


if __name__ == "__main__":
    main()
