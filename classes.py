class Player:
    def __init__(self, name: str, speed: int, strength: int, magic: int) -> None:
        self.name = name
        self.speed = speed
        self.strength = strength
        self.magic = magic

    def warrior(self) -> None:
        self.speed = max(self.speed - 5, 1)
        self.strength = min(self.strength + 5, 20)
        self.magic = max(self.magic - 5, 1)

    def ranger(self) -> None:
        self.speed = min(self.speed + 5, 20)
        self.strength = max(self.strength - 5, 1)
        self.magic = max(self.magic - 5, 1)

    def wizard(self) -> None:
        self.speed = max(self.speed - 5, 1)
        self.strength = max(self.strength - 5, 1)
        self.magic = min(self.magic + 5, 20)

class Enemy:
    def __init__(self, name: str, speed: int, strength: int, magic: int) -> None:
        self.name = name
        self.speed = speed
        self.strength = strength
        self.magic = magic

    def power(self) -> int:
        return self.speed * self.strength * self.magic

    def goblin(self) -> None:
        self.speed = min(self.speed + 5, 20)
        self.strength = max(self.strength - 5, 1)
        self.magic = max(self.magic - 5, 1)

    def troll(self)-> None:
        self.speed = max(self.speed - 5, 1)
        self.strength = min(self.strength + 5, 20)
        self.magic = max(self.magic - 5, 1)

    def wraith(self) -> None:
        self.speed = max(self.speed - 5, 1)
        self.strength = max(self.strength - 5, 1)
        self.magic = min(self.magic + 5, 20)
