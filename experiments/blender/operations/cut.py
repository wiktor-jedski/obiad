"""Draw and chop on a fixed board, releasing each section at its strike."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.board_cuts import (
    DICE_PITCH,
    MOON_PITCH,
    aromatic_die,
    mushroom_section,
    onion_half_moon,
    vegetable_round,
)
from assets.utensils.knife import EDGE_Z, knife
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import LAST


def station():
    """Both views use the same fixed framing for board work."""
    board()
    camera((.5, 0, 3.14), 47, 35, 12)
    return knife()


def draw(tool, strokes, lift, *, initial_chops=0):
    """The edge meets the board at the stroke frame. Move to the next lane only when clear."""
    x = -1.9
    for i, (hit, lane, period) in enumerate(strokes):
        start = hit - round(period*.5)
        reach = 0 if i < initial_chops else 3.9
        height = lift if i == 0 else min(lift, 5.85)
        if i == 0:
            key(tool, 1, (x-reach, lane+3, lift+.6))
        key(tool, start, (x-reach, lane, height))
        key(tool, hit, (x, lane, .006-EDGE_Z))
        key(tool, hit+1, (x+.12, lane, .09))
        key(tool, hit+round(period*.34), (x-.7, lane, height))
        if i+1 == len(strokes):
            key(tool, LAST, (x-1, lane+1, height))


def spread(piece, hit, gap, tilt, low=0., delay=0, fan=0.):
    """Clear the edge, then tip back to expose the vertical section."""
    x, y, z = piece.location
    rear = max((child.matrix_basis @ v.co).y for child in piece.children
               if child.type == 'MESH' for v in child.data.vertices)
    for f in range(hit+delay, hit+delay+9):
        t = ease(f, hit+delay, hit+delay+7)
        a = -tilt*t
        key(piece, f, (x+fan*t, y-gap*t, z-rear*sin(a)-low*t*cos(a)), (a, 0, 0))


def mushrooms(view):
    tool = station()
    strikes = [(15+17*i, i+1., 17) for i in range(5)]
    draw(tool, strikes, 6.1)
    for x in (-5.45, 1.65):
        for i in range(6):
            piece, low = mushroom_section((x, .5+i, 0), i)
            hit = strikes[min(i, 4)][0]
            fan = (1 if x > 0 else -1)*(5-i)*1.23
            spread(piece, hit, (5-i)*1.91, min(.65, (5-i)*.37), low, 2 if i == 5 else 0, fan)


def half_moons(view, *, count=5):
    tool = station()
    strikes = [(10, 0, 13)]
    period = 32/(count-1)
    pitch = MOON_PITCH*5/count
    for side, first in [(-1, 32), (1, 69)]:
        row = side*5.15
        cuts = [first+round(period*i) for i in range(count-1)]
        strikes += [(f, row+(i+1-count/2)*pitch, round(period)) for i, f in enumerate(cuts)]
        for x in (-5.32, 1.98):
            half = group('Halved onion')
            for frame in range(10, 26):
                t = ease(frame, 10, 25)
                a = -side*pi/2*(1-t)
                key(half, frame, (x, row*cos(a)+side*.08*(1-t), 3.3*abs(sin(a))), (a, 0, 0))
            for i in range(count):
                piece = onion_half_moon(half, i, count=count)
                n = (count-1-i)*4/(count-1)
                spread(piece, cuts[min(count-2, i)], n*.82, min(.34, n*.21),
                       fan=(1 if x > 0 else -1)*n*1.15)
    draw(tool, strikes, 7.35, initial_chops=1)


def rounds(view):
    tool = station()
    strikes = [(11+i*12, -1.2+i*1.1, 12) for i in range(8)]
    draw(tool, strikes, 4.7)
    for column, x in enumerate((-6.35, -2.13, 2.12)):
        leek = column == 2
        for i in range(9):
            piece = vegetable_round((x, -1.75+1.1*i, 0), i, leek=leek)
            spread(piece, strikes[min(7, i)][0], 1.09*(8-i), min(.56, (8-i)*.24),
                    fan=(column-1)*(8-i)*.73)


def chop(view, *, cloves=2):
    tool = station()
    strikes = [(12+i*11, -.4+i*DICE_PITCH, 11) for i in range(8)]
    draw(tool, strikes, 5.85, initial_chops=len(strikes))
    pieces = [(-4.55, -.4, 3.6, True, '#cf80ac', -2.4)]
    for x, y, width, color in ((2.1, -.4, 1.65, '#fff1cb'), (2.4, 5., 1.62, '#ffebc5')):
        lanes = ((x, 4.1),) if cloves == 2 else ((.85, 3.42), (4.31, 6.25))
        pieces.extend((lane, y, width, False, color, offset) for lane, offset in lanes)
    for x, y, width, onion, color, offset in pieces:
        rows, columns = (6, 6) if onion else (4, 3)
        for i in range(rows):
            loc = (x, y+DICE_PITCH*(i-.5), 0)
            for j in range(columns):
                piece = aromatic_die(loc, i, j, rows, columns, width, color, onion=onion)
                hit = strikes[min(7, i+(5 if y > 0 else 0))][0]
                key(piece, hit, piece.location, (0, 0, 0))
                shift = 1.37*((columns-1)/2-j) + offset
                gap = (rows-i)*(1.55 if onion else 1.23) + (4.34 if not onion and y < 0 else 0)
                lane = piece.location.y
                key(piece, hit+4, (x+shift*.72, lane-gap*.68, 0), (0, 0, 0))
                tilt = -.21-.13*cos(3*i+j)
                key(piece, hit+8, (x+shift+.25*sin(2*i+j), lane-gap+.19*sin(i+j), -.53*sin(tilt)),
                    (tilt, 0, .13*sin(4*i+j)))
