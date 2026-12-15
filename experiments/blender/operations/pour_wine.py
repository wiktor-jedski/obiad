"""Measure wine in a stemmed glass and drain it around the low rim."""

from math import pi

from assets.containers.stemware import WELL, wine_glass
from core.motion import ease
from effects.liquids import horizontal_cut, set_level
from operations.pour import flow, tip, volume

WINE = '#ecd66b'


def _solve(ml, maximum, remaining):
    lo, hi = 0., maximum
    for _ in range(19):
        mid = (lo+hi)/2
        if remaining(mid) > ml:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def white_wine(lip, level, *, start=9, end=39, ml=240, offset=13):
    goblet = wine_glass()
    plane = horizontal_cut('Dry white wine', [(0, WELL[0][1]), *WELL, (0, 0)], WINE, goblet)
    contact = _solve(ml, pi/2, lambda a: volume(WELL, a, 0))
    approach = max(1, start-18)
    angles = tip(goblet, plane, WELL, lip, contact, start, end, approach=approach,
                 retreat=(end+5, end+21), offset=offset)
    # The bulb narrows toward its base. Maintain the exact charge through the approach.
    for f in range(approach, start):
        theta = contact*ease(f, approach, start)
        head = _solve(ml, 12, lambda h, a=theta: volume(WELL, a, h))
        set_level(plane, f, lip[2]-head)
    flow('White wine stream', WINE, lip, -2.8 if offset > 0 else 2.8, level, .82,
         angles, 5, highlight='#fff8c4')
    return goblet
