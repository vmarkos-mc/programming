# Player class

class Player:
    def __init__(self, x = 0, y = 0):
        '''Initialised player, by default at (0, 0).'''
        self.__visited = set()
        self.set_location(x, y)


    def set_location(self, x, y):
        '''Updates player coordinates'''
        self.x = x
        self.y = y
        self.__visited.add((x, y))


    # This makes visited read only, i.e., we cannot externally set player.visited
    # However, we can directly set player._visited
    @property
    def visited(self):
        return self.__visited


    @property
    def location(self):
        return (self.x, self.y)
        


    # Overriden Magic Functions
    def __str__(self):
        '''Prints a 'p' character, indicating the player.'''
        return 'p'