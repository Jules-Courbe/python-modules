#!/usr/bin/env  python3

import typing
import random


def gen_event() -> typing.Generator[tuple, None, None]:
    players: list = ["charlie", "bob", "alice", "dylan"]
    activities: list = ["run", "eat", "grab", "move", "climb",
                        "swim", "release"]
    both: tuple = (str, str)
    both = random.choice(players), random.choice(activities)
    yield both


def consume_event(
    ten: list[tuple]
) -> typing.Generator[list[tuple], None, None]:
    new_ten: list[tuple] = ten[:]
    pos: int = 0
    print("Built list of 10 events:", ten)
    print(new_ten)
    for i in range(len(new_ten)):
        pos = random.randint(0, len(new_ten) - 1)
        print("Got event from list: ", new_ten[pos])
        new_ten.pop(pos)
        yield new_ten


def main() -> None:
    print("=== Game Data Stream Processor ===")
    ten: list[tuple] = []
    e = next(gen_event())
    for i in range(0, 1000):
        print(f"Event {i}: ", e)
        e = next(gen_event())
    for i in range(0, 10):
        e = next(gen_event())
        ten.append(e)
    for event in consume_event(ten):
        print("Remains in list:", event)


if __name__ == "__main__":
    main()
