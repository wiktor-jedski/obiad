"""Four separate banks of food. Crosscut the batons, pepper panels, scored bulb and link."""

from math import pi, sin

from assets.cookware.board import board
from assets.ingredients import courgette_dice, onion_grid
from assets.ingredients.red_pepper_dice import red_die
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.cured_dice import cut_link


def _cuts(tool, first, period, center, rows, pitch):
    bank = group('Crosscut lane', (center, -2, 0))
    bank.rotation_euler.z = -pi/2
    for i in range(rows-1):
        x = center+pitch*(i+1-rows/2)
        stroke(tool, first+period*i, (x, -2), -pi/2, 2.82, 4.65, period)
    return bank


def dice(view):
    board()
    tool = knife()
    key(tool, 1, (-16, 1, 5), (0, 0, -pi/2))
    squash = _cuts(tool, 7, 7, -14.1, 3, courgette_dice.PITCH)
    for i in range(3):
        hit = 7+7*min(1, i)
        y = (i-1)*courgette_dice.PITCH
        for col in range(4):
            x = (col-1.5)*2.42
            block = courgette_dice.quarter(squash, side=(-1)**(col+1))
            key(block, hit, (x, y, 0), (0, 0, 0))
            key(block, hit+6, (x*(1+.34*(3-i)), y-.56*(2-i), 0), (0, 0, .13*sin(i+col)))
    pepper = _cuts(tool, 21, 4, -6.64, 7, .77)
    for i in range(7):
        hit = 21+4*min(i, 5)
        for col in range(9):
            x, y = (col-4)*.83, (i-3)*.77
            piece = red_die(pepper, (x, y, 0))
            key(piece, hit, (x, y, 0), (0, 0, 0))
            key(piece, hit+5, (x*1.65+.13*sin(i+col), y-.17*(6-i), 0), (0, 0, .15*sin(col-i)))
    bulb = _cuts(tool, 49, 5, 1.33, onion_grid.COUNT, onion_grid.PITCH)
    for i, col, layer, piece in onion_grid.onion_grid(bulb):
        x, y, z = piece.location
        hit = 49+5*min(i, onion_grid.COUNT-2)
        for f in range(hit, hit+10):
            move = ease(f, hit, hit+6)
            fall = ease(f, hit+6, hit+9)
            dx = -(6*onion_grid.PITCH+2.94)*layer+.43*(col-2.5)+.095*sin(i+col)
            key(piece, f, (x+dx*move, y-.34*(5-i)*move, z*(1-fall)), (0, 0, .12*fall*sin(i-col)))
    key(tool, 74, (6, -4, 5.29), (0, 0, -.77))
    cut_link(tool, 78, 105, x=10.14, y=-5.88)
    cam = camera((0, 0, 0), 55)
    for f in FRAMES:
        pan = ease(f, 64, 83)
        frame_camera(cam, f, (-5+10*pan, -3+1.6*pan, 2.72), 53+3*pan,
                     38 if view == 'main' else 54, -22+25*pan)
