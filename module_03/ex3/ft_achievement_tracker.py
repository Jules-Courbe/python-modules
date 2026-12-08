#!/usr/bin/env  python3

import random


def gen_player_achievements() -> set:
    achievements_use = set()
    achievements = {
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
        'Boss Slayer'
    }
    player = ('Alice', 'Bob', 'Charlie', 'Dylan')
    achievements_use = random.sample(list(achievements), random.randint(2, 4))
    player_use = random.sample(player, 1)[0]
    print(f"Player {player_use}:", achievements_use)
    return (achievements)


def display_achievement():
    achievements = {
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
        'Boss Slayer'
    }
    print("All distinct achievements:", achievements)


def common_achievement(new_set: set) -> None:
    print("Common achievements:", new_set)


def main() -> None:
    new_set = set()
    print("=== Achievement Tracker System ===")
    new_set = new_set.intersection(gen_player_achievements())
    new_set = new_set.intersection(gen_player_achievements())
    new_set = new_set.intersection(gen_player_achievements())
    new_set = new_set.intersection(gen_player_achievements())
    display_achievement()
    common_achievement(new_set)


if __name__ == "__main__":
    main()
