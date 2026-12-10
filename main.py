#!/usr/bin/env python3
from adventure import adventure
from player import create_player


def main():
    hero = create_player()
    print(f"Speed: {hero.speed}, Strength: {hero.strength}, "
          f"Magic: {hero.magic},")
    adventure()

if __name__ == "__main__":
    main()
