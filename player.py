import random

from classes import Player


def roll_d20() -> int:
    input("Press Enter to roll a d20")
    return random.randint(1, 20)


def create_player() -> Player:
    name = input("What is your name, adventurer? ").strip().title()
    print(f"Greetings, {name}. Your quest begins...")
    print("-----------------------------------------")

    # Keep asking until the player picks a valid class
    valid_classes = ("warrior", "ranger", "wizard")
    while True:
        choice = input("Please pick either Warrior, Ranger or Wizard: ").strip().lower()
        if choice in valid_classes:
            break
        print("That's not a valid class, try again.")

    print(f"Your class is {choice.title()}")

    speed = roll_d20()
    strength = roll_d20()
    magic = roll_d20()

    player = Player(name, speed, strength, magic)

    # Apply the class bonuses/penalties
    if choice == "warrior":
        player.warrior()
    elif choice == "ranger":
        player.ranger()
    elif choice == "wizard":
        player.wizard()

    return player
