class Player:
    # инициализация - метод
    def __init__(self, name=None, age=1):
        self.name = name
        self.age = age

    def __str__(self):
        return self.name

