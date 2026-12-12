"""Draw across a narrow lane or a pair and fan the slices toward the viewer."""

from math import cos, sin

from assets.cookware.board import board
from assets.ingredients.caprese import QUARTER_INCH, ROUNDS, round_slice
from assets.ingredients.chiffonade import STRIPS, WIDTH, basil_stack
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from core.timing import LAST


def stroke(tool, hit, point, angle, reach, height, period):
    """Draw along a diagonal edge; do not advance to the next lane until clear."""
    x, y = point
    for t, d, z in ((-.45, -reach, height), (0, 0, .006), (.41, -.23, height)):
        key(tool, hit+t*period, (x+d*cos(angle), y+d*sin(angle), z), (0, 0, angle))


def _fan(pieces, strikes, x, y, gap, direction):
    rims = [[v.co for child in piece.children for v in child.data.vertices] for piece in pieces]
    height = -min(v.z for rim in rims for v in rim)
    for i, piece in enumerate(pieces):
        n = ROUNDS-i
        hit = strikes[min(i, ROUNDS-1)]
        row = y+(i-4.5)*QUARTER_INCH
        for f in range(hit, hit+9):
            t = ease(f, hit, hit+8)
            a = -min(.52, n*.21)*t
            # The heel sits higher than the middle of the fruit before release.
            seat = -min(v.z*cos(a)+v.y*sin(a) for v in rims[i])
            z = seat+(height+min(v.z for v in rims[i]))*(1-t)
            key(piece, f, (x+direction*n*t*.51, row-gap*n*t, z), (a, 0, 0))


def crosscut(view, *, cheese):
    board()
    tool = knife()
    camera((.65, 0, 3.65), 48, 41 if view == 'main' else 55, 5)
    pitch = 5.5
    height = 6.65 if cheese else 5.38
    key(tool, 1, (-6, 4, height+.35))
    # The full set of three large rounds would extend beneath the grip. Slice
    # the forward one first, then draw the flat of the blade across the pair.
    for x, y, first, columns in ((-6.1, -1.1, 9, [(-8.1, -1)]),
                                 (1.55, 6.05, 58, [(-1.28, 0), (5.58, 1)])):
        strikes = [first+round(i*pitch) for i in range(ROUNDS)]
        for i, hit in enumerate(strikes):
            stroke(tool, hit, (x, y+(i-4)*QUARTER_INCH), 0, 3.35, height, pitch)
        for center, direction in columns:
            pieces = [round_slice(i, cheese=cheese, batch=direction+1) for i in range(-1, ROUNDS)]
            _fan(pieces, strikes, center, y, .86 if direction == -1 else 1.62, direction)
    key(tool, LAST, (0, 8.2, height))


def chiffonade(view):
    board()
    tool = knife()
    camera((2.3, 0, 1.7), 41, 52 if view == 'main' else 63, 5)
    hits = [11+9*i for i in range(STRIPS-1)]
    key(tool, 1, (-2, 5, 3.65))
    for i, hit in enumerate(hits):
        y = 3.8+(i+.5-STRIPS//2)*WIDTH
        stroke(tool, hit, (0, y), 0, 3.5, 3.18, 9)
    key(tool, LAST, (-1, 8, 3.18))
    for c in range(3):
        for i in range(STRIPS):
            stack, curl = basil_stack(i, c)
            hit = hits[min(i, STRIPS-2)]
            x, y = 4.95*(c-1), 3.8+(i-STRIPS//2)*WIDTH
            n = STRIPS-1-i
            key(stack, hit, (x, y, 0), (0, 0, 0))
            key(stack, hit+9, (x+.52*n*(c-1)+.26*sin(i), y-1.17*n, 0),
                (0, 0, .069*sin(1.51*i+c)))
            for f, amount in ((hit+3, 0), (hit+12, 1)):
                curl.value = amount
                curl.keyframe_insert('value', frame=f)
