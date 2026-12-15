"""Unwrap three onions and turn each pair of halves onto their cut faces."""

from math import pi, sin

from assets.cookware.board import board
from assets.ingredients.board_cuts import MOON_PITCH, onion_half_moon
from assets.ingredients.peels import ONION_R, onion
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.cut import spread
from operations.peel import peel_onion_skin


def slice_three(view):
    board()
    tool = knife()
    key(tool, 1, (39, -8.17, 8.3))
    key(tool, 15, (39, -8.17, 8.3))
    for row in range(3):
        y = (row-1)*8.17
        start, split, slice_at = 1+row*2, 27+8*row, 49+18*row
        bulb = onion(-4.3, y)
        skins = group('Onion papers', bulb.location)
        peel_onion_skin(skins, start, 1, 10)
        key(skins, start+17, skins.location)
        key(skins, start+26, (-32, y, 0))
        key(bulb, start+17, bulb.location)
        key(bulb, start+23, (-1, y, 0))
        for part in bulb.children:
            hidden_at(part, split-1, False)
            hidden_at(part, split, True)
        key(tool, split-4, (-4.2, y, 7.6))
        key(tool, split, (-.7, y, .012))
        key(tool, split+3, (-.7, y, 7.6))
        for side in (-1, 1):
            half = group('Turned half')
            for f in range(split, split+13):
                shift = ease(f, split, split+6)
                roll = ease(f, split+6, split+12)
                a = -side*pi/2*(1-roll)
                key(half, f, (-1+side*3.58*shift, y+side*.4*shift*(1-roll), ONION_R*abs(sin(a))), (a, 0, 0))
            for i in range(5):
                moon = onion_half_moon(half, i)
                for part in moon.children:
                    hidden_at(part, split-1, True)
                    hidden_at(part, split, False)
                spread(moon, slice_at+4*min(i, 3), (4-i)*.32, min(.12, (4-i)*.081), fan=side*(4-i)*1.61)
        for i in range(4):
            hit = slice_at+4*i
            lane = y+(i-1.5)*MOON_PITCH
            key(tool, hit-2, (-4.2, lane, 4.77))
            key(tool, hit-1, (-2, lane, 2.4))
            key(tool, hit, (-.77, lane, .012))
            key(tool, hit+1, (-.53, lane, 4.77))
    key(tool, 105, (1.4, 10.1, 6))
    camera((.5, 0, 3.26), 51 if view == 'main' else 55, 42 if view == 'main' else 58, 3)
