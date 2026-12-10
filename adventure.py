import os

from combat import combat
from enemy import create_enemy
from player import create_player


def adventure():
    hero = create_player()
    inventory = []
    rooms = {
            "hall": {
                "south": "kitchen",
                "east": "dining room",
                "west": "lounge",
            },
            "kitchen": {
                "north": "hall",
                "west": "pantry",
                "enemy": "troll",
            },
            "dining room": {
                'west': 'hall',
                'south': 'garden',
            },
            "lounge": {
                "east" : "hall",
                "enemy" : "goblin",
                "item" : "treasure",
            },
            "garden": {
                'north': 'dining room',
            },
            "pantry": {
                "east": "kitchen",
                "item": "key",
            },
        }
    current_room = "hall"
    os.system("clear")

    def showInstructions():
        print("""
            Adventure
            ========
            Commands:
            go [direction]
            get [item]
        """)
        print(f"{hero.name} : Speed {hero.speed} : Strength {hero.strength} : Magic {hero.magic}")

    def showStatus():
        directions = []
        for key in rooms[current_room]:
            if key == "enemy" or key == "item":
                continue
            directions.append(key)

        print("---------------------------")
        print("You are in the " + current_room)
        print("Directions : " + ", ".join(directions))
        print("Inventory : " + str(inventory))
        if "item" in rooms[current_room]:
            print("You see a " + rooms[current_room]["item"])
        print("---------------------------")

    while True:
        showInstructions()
        showStatus()

        move = ''
        while move == '':
            move = input('>')
        move = move.lower().split(' ', 1)
        os.system("clear")


        if len(move) < 2:
            print('Type a command and a target, e.g. "go south".')
            continue

        action, target = move

        if action == 'go':
            if target in rooms[current_room]:
                previous_room = current_room
                current_room = rooms[current_room][target]

                if 'enemy' in rooms[current_room]:
                    enemy_name = rooms[current_room]['enemy']
                    print(f'As soon as you enter the room you are attacked by a {enemy_name}!')
                    enemy = create_enemy(enemy_name)
                    print(f'Speed: {enemy.speed}  Strength: {enemy.strength}  Magic: {enemy.magic}')
                    battle = combat(hero, enemy)
                    if battle == "win":
                        print(f"Congratulations {hero.name} you were victorious against the {enemy.name}.")
                        del rooms[current_room]['enemy']
                    elif battle == "equal":
                        print(f"After a long battle against the {enemy_name}, {hero.name} was pushed back into the previous location")
                        current_room = previous_room
                    elif battle == "lose":
                        print("GAME OVER.......")
                        print(f"{hero.name} was killed by the {enemy.name}")
                        break
            else:
                print("You can't go that way!")
        elif action == 'get':
            if rooms[current_room].get('item') == target:
                inventory.append(target)
                print(target + ' got!')
                del rooms[current_room]['item']
            else:
                print("Can't get " + target + '!')

        if current_room == 'garden' and 'key' in inventory and 'treasure' in inventory:
            print('You escaped the house using the key on the garden gate with the treasure... YOU WIN!')
            break
