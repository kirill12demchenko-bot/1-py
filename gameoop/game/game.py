from classes.Player import Player


class Game:
    def __init__(self):
        warrior = Player("Bomba", 10)
        print(warrior.age)


if __name__ == '__main__':
    game = Game()