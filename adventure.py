from enemy import create_enemy


def adventure():
    inventory = []
    rooms = {
        'hall': {
            'south': 'kitchen',
            'east': 'dining room',
            'west': 'lounge',
            'item': 'key',
        },
        'kitchen': {
            'north': 'hall',
            'west': 'pantry',
            'enemy': 'troll',
        },
        'dining room': {
            'west': 'hall',
            'south': 'garden',
            'item': 'potion',
        },
        'lounge': {
            'east': 'hall',
            'enemy': 'goblin',
        },
        'garden': {
            'north': 'dining room',
        },
        'pantry': {
            'east': 'kitchen',
            'item': 'cookie',
        },
    }
    current_room = 'hall'

    print('''
        Adventure
        ========
        Commands:
        go [direction]
        get [item]
    ''')

    while True:
        print('---------------------------')
        print('You are in the ' + current_room.title())
        print('Inventory : ' + str(inventory))
        if 'item' in rooms[current_room]:
            print('You see a ' + rooms[current_room]['item'])
        print('---------------------------')

        move = ''
        while move == '':
            move = input('>')
        move = move.lower().split(' ', 1)

        if len(move) < 2:
            print('Type a command and a target, e.g. "go south".')
            continue

        action, target = move

        if action == 'go':
            if target in rooms[current_room]:
                current_room = rooms[current_room][target]

                if 'enemy' in rooms[current_room]:
                    enemy_name = rooms[current_room]['enemy']
                    print(f'As soon as you enter the room you are attacked by a {enemy_name}!')
                    enemy = create_enemy(enemy_name)
                    print(f'Speed: {enemy.speed}  Strength: {enemy.strength}  Magic: {enemy.magic}')
                    # your fight code goes here
                    # once the enemy is beaten:
                    # del rooms[current_room]['enemy']
            else:
                print("You can't go that way!")

        elif action == 'get':
            if rooms[current_room].get('item') == target:
                inventory.append(target)
                print(target + ' got!')
                del rooms[current_room]['item']
            else:
                print("Can't get " + target + '!')
