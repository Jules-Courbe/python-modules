
def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))

    def recursive(days: int, i: int = 1) -> None:
        if i <= days:
            print(f"Day {i}")
            recursive(days, i + 1)
        else:
            print("Harvest time!")
    recursive(days)
