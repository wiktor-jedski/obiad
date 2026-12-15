"""Cut two flattened pepper walls into strips, quarter-turn and crosscut."""

from math import pi, sin

from assets.cookware.board import board
from assets.ingredients.onion_grid import onion_grid
from assets.ingredients.red_pepper_dice import red_die
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from operations.crosscuts import stroke


def dice(view, *, onion=False):
    board()
    tool = knife()
    camera((1.5, 0, 3.2), 49, 43 if view == 'main' else 59, 4)
    if onion:
        for row, col, layer, piece in onion_grid(None):
            piece.location = (-16.4+1.31*col, -7.3+1.33*row+8.1*layer, 0)
    walls = group('Pepper walls')
    key(tool, 1, (0, -3, 4.7))
    for i in range(7):
        stroke(tool, 7+5*i, (1.3, (i-3)*.775), 0, 2.3, 3.36, 5)
    key(tool, 45, (1, -3, 5.2))
    for frame in range(40, 51):
        u = ease(frame, 40, 50)
        key(walls, frame, (2, 1.53*u, 0), (0, 0, pi*u/2))
    for bank in range(2):
        centre = (bank-.5)*6.46
        for column in range(7):
            x = centre+(column-3)*.83
            cut = 55+4*(bank*6+min(column, 5))
            if column < 6:
                stroke(tool, cut, (1.3, 1.53+x+.415), 0, 2.35, 3.36, 4)
            for row in range(8):
                y = (row-3.5)*.775
                part = red_die(walls, (x, y, 0))
                hit = 7+5*min(row, 6)
                key(part, hit, part.location)
                y -= .13*(7-row)
                key(part, hit+3, (x, y, 0))
                key(part, cut, (x, y, 0), (0, 0, 0))
                dx = -.39*(13-column-bank*7)+.07*sin(row+column)
                dy = .48*(row-3.5)+.1*sin(3*column+row)
                key(part, cut+5, (x+dx, y+dy, 0), (0, 0, .13*sin(row+column)))
    key(tool, 105, (1.3, 8, 3.3))
