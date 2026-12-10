# Game Grid class

from Player import Player

class Grid:
    def __init__(self, size):
        self.size = size
        # It is a python convention to indicate private fields by a starting _.
        # Private fields are fields we do not want others to use / modify etc.
        self._player = Player(0, size - 1)