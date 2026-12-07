import random


def roll_d20():

    while True:
        input("Press Enter to roll a d20 (Ctrl+C to quit)...")
        result = random.randint(1, 20)
        print(f"You rolled a {result}")
        if result == 20:
            print("Critical hit!")
        elif result == 1:
            print("Critical fail!")
        return random.randint(1, 20)
