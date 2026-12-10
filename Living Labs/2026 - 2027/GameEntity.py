# Game Grid class

from random import randrange
from Player import Player
from utils import Actions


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
        while len(self.__relics) < self.size:
            x = randrange(self.size)
            y = randrange(self.size)
            # Since this is a set, this is not guaranteed to add a new element all the time.
            if (x, y) != self.__player.location:
                self.__relics.add((x, y))


    @property
    def is_over(self):
        return self.__relics_collected == self.size


    def make_move(self, move):
        '''Computes the new player position, clamping the player into the grid.'''
        x, y = self.__player.location # Tuple unpacking
        if move == Actions.UP and y > 0:
            self.__player.set_location(x, y - 1)
        elif move == Actions.DOWN and y < self.size - 1:
            self.__player.set_location(x, y + 1)
        elif move == Actions.LEFT and x > 0:
            self.__player.set_location(x - 1, y)
        elif move == Actions.RIGHT and x < self.size - 1:
            self.__player.set_location(x + 1, y)
        # Update relics collected count
        if self.__player.location in self.__relics:
            self.__relics_collected += 1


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