#!/usr/bin/env  python3


def secure_arhive(file_name: str, action: int, content:
                  str) -> tuple[True | False, str]:
    try:
        if action == 0:
            print(f"Using '{file_name}' to read from a nonexistent file:")
            with open(file_name, "r") as f:
                print(f.read())
        elif action == 1:
            print(f"Using '{file_name}' to write previous content to a new"
                  "file:")
            with open(file_name, "w") as f:
                f.write(content)
                print(f"({True}, 'Content successfully written to file')")
    except FileNotFoundError as error:
        print(f'({False}, "{error})"')
        return
    except PermissionError as error:
        print(f'({False}, "{error})"')
        return


def main() -> None:
    print("=== Cyber Archives Security ===")
    secure_arhive("fileb.txt", 0, "hello new world")
    print()
    secure_arhive("/efi", 0, "hello new world")
    print()
    secure_arhive("file.txt", 0, "hello new world")
    print()
    secure_arhive("new_file.txt", 1, "hello new world")


if __name__ == "__main__":
    main()
