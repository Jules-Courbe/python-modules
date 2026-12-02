#!/usr/bin/env  python3

def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        print("Testing operation 0...")
        x = "abc"
        int(x)
    if operation_number == 1:
        print("Testing operation 1...")
        x = 5 / 0
    if operation_number == 2:
        print("Testing operation 2...")
        f = open("/non/existent/file", "r")
        print(f.read())
    if operation_number == 3:
        print("Testing operation 3...")
        'a' + 5
    else:
        print(f"Testing operation {operation_number}...")
        print("Operation completed successfully")


def test_error_types() -> None:
    for i in range(4):
        try:
            garden_operations(i)
        except ValueError as e:
            print("Caught ValueError:", e)
        except ZeroDivisionError as e:
            print("Caught ZeroDivisionError:", e)
        except FileNotFoundError as e:
            print("Caught FileNotFoundError:", e)
        except TypeError as e:
            print("Caught TypeError:", e)
        print("Operation completed successfully")

    try:
        garden_operations(4)
    except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
        print("Caught error:", e)
    else:
        print("\nAll error types tested successfully!")


def main() -> None:
    print("=== Garden Error Types Demo ===")
    test_error_types()


if __name__ == "__main__":
    main()
