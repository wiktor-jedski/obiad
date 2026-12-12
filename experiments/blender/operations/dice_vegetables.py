"""Cross-cut root vegetables, measure a cup, and keep chopped leafy tops separate."""

from math import cos, pi, sin

from assets.containers.dry_measure import FLOOR, dry_measure
from assets.ingredients.board_cuts import DICE_PITCH, aromatic_die
from assets.ingredients.celery import celery_leaf, stalk_piece
from assets.ingredients.roots import PITCH, column
from core.motion import ease, key
from operations.cut import draw, spread, station


def _turn(piece, x, y, end_x, side):
    """Turn the batons a quarter-turn without moving the board or changing their size."""
    dx, dy = piece.location.x-x, piece.location.y-y
    for f in range(29, 43):
        t = ease(f, 29, 42)
        a = pi*t/2
        cx = x+(end_x-x)*t+side*1.98*sin(pi*t)
        cy = y+(2.6-y)*t
        key(piece, f, (cx+dx*cos(a)-dy*sin(a), cy+dx*sin(a)+dy*cos(a), 0), (0, 0, a))


def _measure(piece, row, col, target):
    start = 67+5*row
    x, y, _ = piece.location
    key(piece, start, (x, y, 0), (0, 0, pi/2))
    # Turn alternate stacks while they are still clear of their neighbours,
    # so the rounded outer faces don't reassemble in the measuring cup.
    angle = pi/2+((row+2*col)%3-1)*pi/2
    key(piece, start+7, (x+.8, y-1.6, 6.43), (0, 0, angle))
    key(piece, start+14, (*target, 6.43))
    key(piece, start+20, (*target, FLOOR))


def dice_roots(view):
    tool = station()
    cup = dry_measure((9.95, -6.9, 0))
    lengthwise = [(9+i*8, (i+1)*PITCH, 8) for i in range(3)]
    across = [(47+i*9, 2.6+(i-1)*PITCH, 9) for i in range(3)]
    draw(tool, lengthwise+across, 5.85, initial_chops=6)
    key(tool, 76, (-2.9, 8.53, 5.85))
    # Start with peeled slabs laid flat. Each stack of three celeriac dice
    # stays together: 3 x 4 stacks fit the one-cup measure.
    for celeriac, x, end_x, count in [(False, -5.84, -5.18, 4), (True, 1.49, 2.13, 3)]:
        side = 1 if celeriac else -1
        for i in range(count):
            dy = (i+.5)*PITCH
            for row in range(4):
                dx = x+(row-1.5)*PITCH
                piece, top = column((dx, dy, 0), i, row, celeriac=celeriac)
                hit = lengthwise[min(i, count-2)][0]
                key(piece, hit, piece.location)
                key(piece, hit+4, (dx, dy-.18*(count-i-1), 0))
                _turn(piece, x, count*PITCH/2, end_x, side)
                hit = across[min(row, 2)][0]
                px, py, _ = piece.location
                key(piece, hit, piece.location)
                gap = (3-row)*(1.12 if celeriac else 2.34)
                shift = .78*(1-i) if celeriac else -2.63+.8*(1.5-i)+.19*cos(row+i)
                key(piece, hit+6, (px+shift, py-gap, 0))
                if celeriac:
                    _measure(piece, row, i, (cup.location.x+(1-i)*PITCH, cup.location.y+(row-1.5)*PITCH))
                else:
                    # The upper slab slips off its neighbour into the cleared lane.
                    key(top, hit+4, top.location, (0, 0, 0))
                    key(top, hit+9, (-1.98, 0, PITCH))
                    key(top, hit+14, (-2.04, .37*cos(row+i), 0), (0, 0, .14*sin(3*row+i)))


def _chop_onion(hits, first, x):
    for row in range(5):
        i = first+row
        hit, lane, _ = hits[i]
        for col in range(5):
            loc = (x, lane-DICE_PITCH/2, 0)
            piece = aromatic_die(loc, row, col, 5, 5, 2.91, '#edc274', onion=True)
            key(piece, hit, loc, (0, 0, 0))
            shift = 1.32*(2-col)-3.72+.16*sin(i*2+col)
            tilt = -.21-.13*cos(3*i+col)
            key(piece, hit+7, (x+shift, loc[1]-.735*(10-i), -.53*sin(tilt)),
                (tilt, 0, .1*sin(4*i+col)))


def _chop_leaves(hits, x, side):
    for tier in range(3):
        for branch in (0, side):
            piece = celery_leaf(tier=tier, side=branch)
            hit = hits[min(8+tier, 9)][0]
            y = hits[7][1]+(tier+.5)*DICE_PITCH
            key(piece, hit, (x, y, 0))
            pos = x+.41*branch, y-(2-tier)*.54, 0
            key(piece, hit+6, pos)
            key(piece, 89, pos)
            key(piece, 97, (pos[0]+7.94, pos[1], 0))
            key(piece, 103, (pos[0]+9.13, pos[1]-3.2+.22*branch, 0))


def chop_onion_and_celery(view):
    tool = station()
    hits = [(10+i*8, -3.25+i*DICE_PITCH, 8) for i in range(10)]
    draw(tool, hits, 4.7, initial_chops=len(hits))
    key(tool, 1, (-1.9, 5.5, 5.3))
    for first in (0, 5):
        _chop_onion(hits, first, -5.27)
    for x, side in ((.09, -1), (2.49, 1)):
        for i, (hit, lane, _) in enumerate(hits[:8]):
            piece = stalk_piece()
            piece.location = x, lane-DICE_PITCH/2, 0
            spread(piece, hit, 1.18+.71*(8-i), .37, fan=(.33+.14*side)*(8-i))
        _chop_leaves(hits, x, side)
