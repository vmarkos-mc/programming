# Game Grid class

from random import randrange
from Player import Player

class GameEntity:
    def __init__(self, size):
        self.size = size
        # It is a python convention to indicate private fields by a starting _.
        # Private fields are fields we do not want others to use / modify etc.
        self.__player = Player(0, size - 1)
        self.__initialize_relics()
        self.__relics_collected = 0


    def __initialize_relics(self):
        '''Generates a set of randomly chosen points, serving as relic locations.'''
        self.__relics = set()
        while len(self._relics) < self.size:
            x = randrange(self.size)
            y = randrange(self.size)
            # Since this is a set, this is not guaranteed to add a new element all the time.
            if (x, y) != self.__player.location:
                self.__relics.add((x, y))


    @property
    def is_game_over(self):
        return self.__relics_collected == self.size


    # Overriden Magic Functions
    def __str__(self):
        game_str = ''
        SEP = ' '
        for i in range(self.size):
            for j in range(self.size):
                # Recall: rows grow on y, columns grow on x.
                if self.__player.location == (j, i):
                    game_str += f'{self.__player}{SEP}'
                elif (j, i) in self.__player.visited:
                    if (j, i) in self.__relics:
                        game_str += f'+{SEP}'
                    else:
                        game_str += f'.{SEP}'
                else:
                    game_str += f'*{SEP}'
            game_str += '\n'
        return game_str