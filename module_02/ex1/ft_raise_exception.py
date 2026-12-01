#!/usr/bin/env  python3

def input_temperature(temp_str: str) -> int:
    if int(temp_str) > 40:
        raise ValueError(f"{temp_str}°C is too hot for plants (max 40°C)")
    if int(temp_str) < 0:
        raise ValueError(f"{temp_str}°C is too cold for plants (min 0°C)")
    else:
        return int(temp_str)


def test_temperature(temp_str: str) -> None:
    print(f"Input data is {temp_str!r}")
    try:
        input_temperature(temp_str)
        print(f"Temperature is now {temp_str}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")


def main() -> None:
    print("=== Garden Temperature Checker ===\n")
    test_temperature("25")
    print()
    test_temperature("abc")
    print()
    test_temperature("100")
    print()
    test_temperature("-50")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
