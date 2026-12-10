# UI class

import msvcrt
from utils import Actions

class UI:
    def __init__(self):
        self.__size = None
        self.__input_map = {
            b'w': Actions.UP,
            b'i': Actions.UP,
            b'a': Actions.LEFT,
            b'j': Actions.LEFT,
            b's': Actions.DOWN,
            b'k': Actions.DOWN,
            b'd': Actions.RIGHT,
            b'l': Actions.RIGHT,
            b'q': Actions.QUIT,
        }


    @property
    def size(self):
        if self.__size is not None:
            return self.__size
        raise NameError(f'Game size has not been initialised yet.')


    def read_grid_size(self):
        '''Asks user to provide grid size (s/m/l) and returns the 
        corresponding number of rows/columns as an integer.'''
        # We use the `.lower()` to make sure input is parsed as lower-case characters.
        size = input('Please, enter game grid size (s/m/l): ').lower()
        while size not in {'s', 'm', 'l', 'd'}:
            size = input('Please, enter game grid size (s/m/l): ').lower()
        if size == 'd':
            return 5
        if size == 's':
            return 15
        if size == 'm':
            return 20
        return 30


    def read_next_move(self):
        '''Gets next move from user and returns it as "wasd".'''
        move = msvcrt.getch() # Read next character
        if move not in self.__input_map.keys():
            move = msvcrt.getch()
        return self.__input_map[move]


    def render(self, game, printover=True):
        if printover:
            print('\x1b[2J\x1b[H\x1b[2B')
        print(game)