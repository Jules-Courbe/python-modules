#!/usr/bin/env  python3

import random


def gen_player_achievements() -> set[str]:
    achievements_use: set[str] | list[str] = set()
    achievements = {
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
        'Boss Slayer'
    }
    achievements_use = random.sample([*achievements], random.randint(4, 9))
    return (set(achievements_use))


def common_achievement(new_set: set) -> None:
    print("Common achievements:", new_set)


def main() -> None:
    print("=== Achievement Tracker System ===")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    print("Player Alice:", alice)
    print("Player Bob:", bob)
    print("Player Charlie:", charlie)
    print(f"Player Dylan: {dylan}\n")
    achievements = {
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
        'Boss Slayer'
    }
    print("All distinct achievements:", achievements)
    print("\n:All distinct achievements:", set.union(alice | bob | charlie
          | dylan))
    print("\nCommon achievements:", set.intersection(alice & bob & charlie
          & dylan))
    print("\nOnly Alice has:", alice.difference(bob, charlie, dylan))
    print("Only Bob has:", bob.difference(alice, charlie, dylan))
    print("Only Charlie has:", charlie.difference(alice, bob, dylan))
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}\n")
    print("Alice is missing:", set.difference(achievements, alice))
    print("Bob is missing:", set.difference(achievements, bob))
    print("Charlie is missing:", set.difference(achievements, charlie))
    print("Dylan is missing:", set.difference(achievements, dylan))


if __name__ == "__main__":
    main()
