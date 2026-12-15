"""Take off the silverskin, draw into batons and crosscut a pork fillet."""

from math import pi, sin

from assets.cookware.board import board
from assets.ingredients.pork_fillet import PITCH, fillet
from assets.ingredients.tenderloin import SEAM, trimmings
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import hidden_at, key
from core.primitives import group
from operations.crosscuts import stroke


def _show(piece, start, end=None):
    if start > 1:
        hidden_at(piece, start-1, True)
        hidden_at(piece, start, False)
    if end:
        hidden_at(piece, end-1, False)
        hidden_at(piece, end, True)


def trim_pork(view):
    board()
    tool = knife()
    camera((.5, 0, 3.4), 49, 39 if view == 'main' else 56, 6)
    key(tool, 1, (-4, -3, 5.18))
    trim = trimmings()
    seam = -1.5*PITCH
    key(trim, 13, (-2, seam-SEAM, 0), (0, 0, 0))
    key(trim, 22, (-2, -6.1, -.8))
    key(trim, 30, (10, -6.1, -.8))
    key(trim, 41, (11, -6.1, -.8))
    for i, f in enumerate((13, 25, 37)):
        stroke(tool, f, (-1.24, seam+i*PITCH), 0, 3.6, 5.43, 12)
    key(tool, 48, (-1, 2, 6.6))
    cuts = [61+11*i for i in range(4)]
    for i, f in enumerate(cuts):
        stroke(tool, f, (-1.84, 1.07+(i-1.5)*PITCH), 0, 3.2, 5.3, 11)
    key(tool, 105, (-1, 8, 5.2))
    batch = group('Turn the strips')
    key(batch, 41, (-2, 0, 0), (0, 0, 0))
    key(batch, 54, (-2, 1.07, 0), (0, 0, pi/2))
    for i, hit in enumerate((1, 25)):
        rest = fillet(batch, lanes=3-i)
        rest.location.y = i*PITCH/2
        _show(rest, hit, hit+12 if i else 25)
    for i in range(3):
        split = 25 if not i else 37
        lane = group('Pork baton', (0, (i-1)*PITCH, 0), batch)
        lane['body'] = lane.name
        key(lane, split, lane.location)
        key(lane, split+6, (0, (i-1)*3.81, 0))
        for j, first in enumerate((split, *cuts)):
            last = cuts[j] if j < 4 else None
            if last:
                rest = fillet(lane, 5-j, 1)
                rest.location.x = j*PITCH/2
                _show(rest, first, last)
            cube = fillet(lane, 1, 1, index=i+3*j)
            cube['body'] = cube.name
            _show(cube, last or first)
            x = (j-2)*PITCH
            key(cube, last or first, (x, 0, 0), (0, 0, 0))
            key(cube, (last or first)+8, (x-1.31*(4-j), .61*(i-1)+.09*sin(i+j), 0),
                (0, 0, .13*sin(3*j-i)))
