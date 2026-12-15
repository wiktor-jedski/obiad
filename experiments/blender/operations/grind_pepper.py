"""Crank the crown and disperse coarse pepper from the burr."""

from math import cos, sin

from assets.ingredients.seasoning import peppercorn
from assets.utensils.pepper_mill import pepper_mill
from core.motion import ease, key
from operations.seasoning import _emit


def grind(parent, level, start=1, end=45, *, spots=None):
    body, cap = pepper_mill(parent)
    if spots is None:
        spots = [(.99*i**.5*cos(2.4*i), .99*i**.5*sin(2.4*i)) for i in range(1, 22)]
    first, last = start+round(.2*(end-start)), end-round(.28*(end-start))
    surface = level(0, 0) if callable(level) else level
    for f in range(start, end+1):
        move = ease(f, first, last)
        off = 1-ease(f, start, first)+ease(f, last, end)
        key(body, f, (-1.6+3.2*move-34*off, 0, surface+7.13))
        key(cap, f, rot=(0, 0, 1.26*sin(17*move)))
    for i, (x, y) in enumerate(spots):
        release = first+round((last-first)*i/(len(spots)-1))
        move = ease(release, first, last)
        piece = peppercorn(parent, (0, 0, 0))
        piece.scale = (.69, .58, .54)
        _emit(piece, release)
        landing = level(x, y) if callable(level) else level
        for dt in range(9):
            t = dt/8
            source = -1.6+3.2*move+.78*cos(i*2.4)
            z = surface+6.97
            key(piece, release+dt, (source+(x-source)*t, .78*sin(i*2.4)*(1-t)+y*t,
                                    z+(landing-z)*t*t), (0, 0, i))
    return body
