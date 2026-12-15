"""Bind around the equator and roll both faces and the rim through a flour bed."""

from math import cos, pi, sin
from random import Random

from assets.cookware.board import board
from assets.cookware.platter import FLOOR, platter
from assets.ingredients.shank import DUSTED, HALF, LANES, RAW, shank
from core.camera import camera
from core.motion import ease, key
from core.primitives import ball, box
from core.timing import FRAMES


def tie_shanks(view):
    board()
    for i, (x, y) in enumerate(LANES):
        start = 2+17*i
        shank(i, (x, 1.14*y, HALF), RAW, tie=(start, start+48))
    camera((0, -.2, 1.8), 42 if view == 'main' else 46, 31 if view == 'main' else 59, 9)


def flour_shanks(view):
    plate = platter('Flour tray', (0, 0, 0))
    flour = box('Flour bed', (0, 0, FLOOR+.31), (24, 26, .62), '#f3e3bb', .3, plate)
    flour['role'] = 'soft'
    rng = Random(492)
    for _ in range(94):
        r = rng.uniform(.12, .39)
        loc = (rng.uniform(-11.86, 11.86), rng.uniform(-12.97, 12.97), FLOOR+.57)
        ball('Flour dust', loc, (1.7*r, r, .73*r), '#fff4da', plate)['role'] = 'soft'
    for i, (x, y) in enumerate(LANES):
        start = 2+i*9
        stages = [[(start+12, RAW), (start+23, DUSTED)], [(start+49, RAW), (start+61, DUSTED)]]
        cut = shank(i, (x, y, 0), RAW, transitions=stages)
        for f in FRAMES:
            t = f-start
            a = pi*ease(t, 22, 53)
            rest = HALF*abs(cos(a))+4.94*sin(a)
            dip = ease(t, 0, 13)-ease(t, 60, 74)
            z = FLOOR+.35+rest+4.4*(1-dip)
            key(cut, f, (x, y+.54*sin(t*.4)*dip, z), (0, a, 0))
    camera((0, 0, 4.5), 46 if view == 'main' else 55, 39 if view == 'main' else 59, 7)
