def combat(hero, enemy):
    hero_power = hero.speed * hero.strength * hero.magic
    enemy_power = enemy.speed * enemy.strength * enemy.magic

    if hero_power > enemy_power:
        result = "win"
    elif hero_power == enemy_power:
        result = "equal"
    else:
        result = "lose"
    return result
