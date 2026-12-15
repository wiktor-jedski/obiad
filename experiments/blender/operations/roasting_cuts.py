"""Draw a blade along the root axis, keeping thick cuts intact for roasting."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.garlic import clove
from assets.ingredients.onion_wedge import wedge
from assets.ingredients.peels import ONION_R
from assets.utensils.knife import EDGE_HALF_WIDTH, knife
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from operations.cut import draw


def split_cloves(view):
    board()
    tool = knife()
    centers = (-6.7, -2.05, 2.6)
    draw(tool, [(22+30*i, y, 26) for i, y in enumerate((-7, 0, 7))], 4.2)
    for i, x in enumerate(centers):
        y = 7*(i-1)
        hit = 22+30*i
        for side in (-1, 1):
            half = clove(loc=(x, y, 0), side=side)
            for f in range(hit, hit+19):
                spread = ease(f, hit, hit+11)
                roll = ease(f, hit+7, hit+18)
                key(half, f, (x, y+side*2.52*spread, 0), (side*roll*pi/2, 0, -.09*side*roll))
    camera((.5, 0, 3.2), 46, 44 if view == 'main' else 64, 6)


def _radial_stroke(tool, frame, angle):
    # The low corner of the leaning edge touches the board, not the blade centre.
    clearance = EDGE_HALF_WIDTH*abs(sin(angle))+.007
    for delta, x, lift in ((-8, -5.5, 7.1), (0, -1.4, 0), (7, -1.4, 7.1)):
        key(tool, frame+delta, (x, -sin(angle)*lift, clearance+cos(angle)*lift), (angle, 0, 0))


def onion_wedges(view):
    board()
    tool = knife()
    _radial_stroke(tool, 12, 0)
    for i, angle in enumerate((pi/4, 0, -pi/4)):
        _radial_stroke(tool, 43+19*i, angle)
    key(tool, 105, (-1.9, 6.4, 6.3), (0, 0, 0))
    for side in (-1, 1):
        half = group('Turned half')
        for f in range(12, 36):
            t = ease(f, 12, 25)
            a = -side*pi/2*(1-t)
            y = side*ONION_R*cos(a)*(1-ease(f, 25, 35))
            key(half, f, (-1.56+3.68*side*t, y, ONION_R*abs(sin(a))), (a, 0, 0))
        for i, (hit, row) in enumerate(((81, 5.2), (81, .78), (62, -1.17), (43, -5.57))):
            segment = wedge(half)
            segment['body'] = segment.name
            for f in range(hit, hit+19):
                slide = ease(f, hit, hit+13)
                turn = ease(f, hit+6, hit+18)
                angle = (i+turn*((3 if i >= 2 else 0)-i))*pi/4
                key(segment, f, (side*.61*slide, row*slide, 0), (angle, 0, 0))
    camera((0, 0, 3.1), 46, 39 if view == 'main' else 61, 8)
