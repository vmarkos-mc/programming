# A dummy class representing a dog

class Cat:
    # Class initialiser
    def __init__(self, name):
        # Initialise dog location
        self.x = 0
        self.name = name

    def meow(self):
        print(f'{self.name} says: Meow!')

    def walk(self):
        self.x += 1
    
    def run(self):
        self.x += 4

    def __str__(self):
        ground = '_' * 10
        ground = ground[:self.x] + '*' + ground[(self.x+1):]
        return ground