class Animal:
    def __init__(self, name):
        self.x = 0
        self.name = name

    def walk(self):
        self.x += 1

    def run(self):
        self.x += 3

    def __str__(self):
        ground = '_' * 10
        ground = ground[:self.x] + '*' + ground[(self.x+1):]
        return ground

class Dog(Animal):
    def bark(self):
        print(f'{self.name} says: Woof!')

    def run(self):
        self.x += 7

class Cat(Animal):
    def meow(self):
        print(f'{self.name} says: Meow!')

    # Overriding the parent implementation of run
    def run(self):
        self.x += 4