"""Peel two bulbs; cut the front pair of halves before advancing to the rear pair."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.onion_grid import COUNT, PITCH, onion_grid
from assets.ingredients.peels import ONION_R, onion
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.crosscuts import stroke
from operations.peel import peel_onion_skin


def dice_pair(view):
    board()
    tool = knife()
    key(tool, 1, (39, -4.5, 9.2))
    key(tool, 20, (39, -4.5, 9.2))
    for batch, lane in enumerate((-4.55, 5.3)):
        bulb = onion(-7+14*batch, lane)
        skins = group('Onion papers', bulb.location)
        peel_onion_skin(skins, 1+2*batch, 1, 10)
        key(skins, 20, skins.location)
        key(skins, 29, (35*(2*batch-1), lane, 0))
        key(bulb, 20, bulb.location)
        key(bulb, 28, (0, lane, 0))
        split = 32+9*batch
        stroke(tool, split, (0, lane), 0, 3.4, 7.6, 8)
        for obj in bulb.children:
            hidden_at(obj, split-1, False)
            hidden_at(obj, split, True)
        first = 52+25*batch
        for i in range(COUNT-1):
            stroke(tool, first+5*i, (0, lane+PITCH*(i+1-COUNT/2)), 0, 1.48, 4.65, 5)
        for side in (-1, 1):
            half = group('Split onion')
            for f in range(split, split+14):
                # The halves need a full bulb width between the lanes before rolling.
                t = ease(f, split, split+6)
                a = -side*pi/2*(1-ease(f, split+6, split+13))
                shift = .48*ease(f, split, split+2)*(1-ease(f, split+6, split+13))
                key(half, f, (side*3.67*t, lane+side*shift, ONION_R*abs(sin(a))), (a, 0, 0))
            for row, col, tier, piece in onion_grid(half):
                hidden_at(piece, split-1, True)
                hidden_at(piece, split, False)
                hit = first+5*min(row, COUNT-2)
                x, y, z = piece.location
                tx = side*4.79+(col-2.5)*2.71+(tier-.5)*1.34+.055*cos(row*col)
                ty = -11.44+batch*10.86+1.6*row+.11*sin(row*1.9+col)-lane
                for f in range(hit, hit+9):
                    move = ease(f, hit, hit+6)
                    fall = ease(f, hit+5, hit+8)
                    key(piece, f, (x+(tx-x)*move, y+(ty-y)*move, z*(1-fall)),
                        (0, 0, .057*move*sin(row+col+tier)))
    key(tool, 105, (-1, 9, 5))
    camera((.85, 0, 2.74), 48, 46 if view == 'main' else 59, 3)
