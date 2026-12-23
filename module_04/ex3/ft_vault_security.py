#!/usr/bin/env  python3


def secure_archive(file_name: str, action: int | str = 0, content:
                   str = "") -> tuple[bool, str]:
    try:
        if action == 0 or action == "read":
            with open(file_name, "r") as f:
                return True, f.read()
        elif action == 1 or action == "write":
            with open(file_name, "w") as f:
                f.write(content)
            return True, "Content successfully written to file"
        else:
            return False, "Unknown action"
    except FileNotFoundError as error:
        return False, f"{error}"
    except PermissionError as error:
        return False, f"{error}"


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    ret: tuple[bool, str]
    print("Using 'secure_archive' to read from a nonexistent file:")
    ret = secure_archive("/not/existing/file")
    print(ret, "\n")
    print("Using 'secure_archive' to read from a inaccessible file:")
    ret = secure_archive("/efi")
    print(ret, "\n")
    print("Using 'secure_archive' to read from a regular file:")
    ret = secure_archive("file.txt")
    print(ret, "\n")
    print("Using 'secure_archive' to write previous content to a new file:")
    ret = secure_archive("new_file.txt", 1, "hello new world")
    print(ret)


if __name__ == "__main__":
    main()
