"""Draw across a pair of small bulbs or adjacent lanes of aromatics."""

from math import cos, sin

from assets.ingredients.aromatic_cuts import MINCE_PITCH, minced
from assets.ingredients.stir_fry_cuts import (
    SHALLOT_SLICES,
    SHALLOT_WIDTH,
    red_chilli,
    scallion_cut,
    shallot,
    split_jalapeno,
)
from core.motion import ease, key
from operations.cut import draw, station


def mince_peppers_and_garlic(view):
    tool = station()
    strikes = [(11+11*i, (1+i)*MINCE_PITCH, 11) for i in range(8)]
    draw(tool, strikes, 4.1, initial_chops=8)
    for lane, x in enumerate((-6.88, -3.27, .38, 3.34)):
        for i in range(9):
            y = (i+.5)*MINCE_PITCH
            hit = strikes[min(7, i)][0]
            for j in range(4):
                piece = minced((x, y, 0), i, 9, j, 4, ginger=False) if lane < 2 else split_jalapeno(i, j)
                key(piece, hit, (x, y, 0))
                dx = (lane-1.42)*3.54+(j-1.5)*.8+.35*sin(i*1.74+lane)
                dy = (8-i)*1.21+.11*sin(3*j+i)
                key(piece, hit+7, (x+dx, y-dy, 0))


def _tip_slice(piece, hit, x, y, dx, dy, angle):
    """Keep the cut on its rolling lower tangent, including the tapered ends."""
    yz = [(p.y, p.z) for child in piece.children if child.type == 'MESH'
          for p in (child.matrix_basis @ v.co for v in child.data.vertices)]
    for f in range(hit, hit+10):
        move = ease(f, hit, hit+6)
        tilt = -angle*ease(f, hit+2, hit+9)
        z = -min(u*sin(tilt)+v*cos(tilt) for u, v in yz)
        key(piece, f, (x+dx*move, y-dy*move, z), (tilt, 0, 0))


def slice_shallots(view):
    tool = station()
    count = SHALLOT_SLICES
    strikes = [(10+i*8, .26+i*SHALLOT_WIDTH, 8) for i in range(count-1)]
    draw(tool, strikes, 5.29)
    for x, side in ((-5.62, -1), (1.54, 1)):
        for i in range(count):
            n = count-1-i
            y = .26+(i-.5)*SHALLOT_WIDTH
            _tip_slice(shallot(i), strikes[min(i, count-2)][0], x, y, n*.62*side, n*.98, min(.42, n*.19))


def cut_chilli_and_scallion(view):
    tool = station()
    strikes = [(9+i*8, -2.13+i, 8) for i in range(11)]
    draw(tool, strikes, 4.28)
    for x, direction in ((-6.49, -1), (-2.28, 0), (2.31, 1)):
        count = 12 if direction == 1 else 9
        for i in range(count):
            n = count-1-i
            piece = scallion_cut(i) if direction == 1 else red_chilli(i)
            _tip_slice(piece, strikes[min(i, count-2)][0], x, -2.63+i,
                       direction*.77*n, .76*n, min(.43, .22*n))
