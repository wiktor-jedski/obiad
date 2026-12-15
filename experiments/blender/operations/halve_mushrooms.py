"""Split button mushrooms through the stalk, open both pairs and fan thinner slices."""

from assets.cookware.board import board
from assets.ingredients.board_cuts import mushroom_section
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import key
from core.primitives import group
from operations.cut import draw, spread


def halve_and_slice(view):
    board()
    tool = knife()
    camera((.21, 0, 3.13), 45, 37 if view == 'main' else 54, 7)
    cuts = [(13, 2, 14), (38, -5, 15), (54, -4, 15), (75, 4, 15), (91, 5, 15)]
    draw(tool, cuts, 6.05)
    for x, side in ((-5.48, -1), (1.66, 1)):
        for bank, dy in enumerate((-5, 1)):
            half = group('Button mushroom half')
            key(half, 13, (0, 0, 0))
            key(half, 29, (0, dy, 0))
            for i in range(3):
                index = bank*3+i
                piece, low = mushroom_section((x, index-.5, 0), index)
                piece.parent = half
                hit = cuts[1+2*bank+min(i, 1)][0]
                spread(piece, hit, (2-i)*2.12, (.65, .39, 0)[i], low,
                       fan=side*(2-i)*2.54)
