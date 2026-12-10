# main.py
# Main entry point for our living game lab

from GameEntity import GameEntity
from UI import UI
from utils import Actions

if __name__ == '__main__':
    ui = UI()
    size = ui.read_grid_size()
    game = GameEntity(size)
    move = ui.read_next_move
    ui.render(game)
    while move != Actions.QUIT and not game.is_over:
        game.make_move(move)
        ui.render(game)
        move = ui.read_next_move()


# A note on coordinate systems.
# In maths we tend to think of the horizontal axis as growing (positive) to the right
# and the vertical axis growing (positive) to the top of the paper / screen.
# In most cases, however, in app design, we revert the y axis to grow towards
# the bottom of the screen. Also, the origin is typically on the top left corner.