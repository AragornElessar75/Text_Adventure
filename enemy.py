import random

from classes import Enemy


def roll_d20() -> int:
    input("Press Enter to roll a d20")
    return random.randint(1, 20)

def create_enemy(name: str) -> Enemy:
    speed = roll_d20()
    strength = roll_d20()
    magic = roll_d20()
    enemy = Enemy(name, speed, strength, magic)

    if name == "goblin":
        enemy.goblin()
    elif name == "troll":
        enemy.troll()
    elif name == "wraith":
        enemy.wraith()

    return enemy
