# A dummy class representing a dog

class Dog:
    # Class initialiser
    def __init__(self, name):
        # Initialise dog location
        self.x = 0
        self.name = name

    def bark(self):
        print(f'{self.name} says: Woof!')

    def walk(self):
        self.x += 1
    
    def run(self):
        self.x += 3

    def __str__(self):
        ground = '_' * 10
        ground = ground[:self.x] + '*' + ground[(self.x+1):]
        return ground