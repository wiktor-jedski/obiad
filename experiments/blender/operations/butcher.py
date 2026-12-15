"""Draw across a slab of streaky bacon or turn a shoulder for the second cut."""

from math import pi

from assets.cookware.board import board
from assets.ingredients.pork import BELLY_COUNT, belly_slice
from assets.ingredients.pork_shoulder import PITCH, cube
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import key
from core.primitives import group
from operations.crosscuts import stroke
from operations.cut import draw, spread


def slice_bacon(view):
    board()
    camera((.5, 0, 3.1), 44, 38 if view == 'main' else 55, 7)
    strikes = [(11+8*i, -1.6+.8*i, 8) for i in range(BELLY_COUNT-1)]
    draw(knife(), strikes, 4.1)
    for i in range(BELLY_COUNT):
        strip = belly_slice(start=.8*i, end=.8*(i+1))
        strip.location = -1.8, -2+.8*i, 0
        n = BELLY_COUNT-i-1
        spread(strip, strikes[min(i, BELLY_COUNT-2)][0], .82*n, min(.82, .15*n), fan=.54*n)


def dice_shoulder(view):
    board()
    camera((1.2, 0, 3.4), 45, 37 if view == 'main' else 58, 8)
    tool = knife()
    key(tool, 1, (-5, 3.2, 6.7))
    for frame in (23, 79):
        stroke(tool, frame, (-1, 0), 0, 1.65, 6.3, 32)
    key(tool, 105, (-2, 4.25, 5.85))
    pivot = group('Turn both halves', (-1, 0, 0))
    key(pivot, 32, rot=(0, 0, 0))
    key(pivot, 60, rot=(0, 0, pi/2))
    for i in range(4):
        x, y = 2*(i % 2)-1, 2*(i//2)-1
        piece = cube(i, pivot)
        piece['body'] = piece.name
        key(piece, 23, (x*PITCH/2, y*PITCH/2, 0))
        for f in (33, 79):
            key(piece, f, (x*PITCH/2, y*3.1, 0), (0, 0, 0))
        key(piece, 98, (x*3.92, y*4.15, 0), (0, 0, .13*x*y))
