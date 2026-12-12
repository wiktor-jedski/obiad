"""Sizzling oil, spreading pan juices and steam."""

from math import cos, sin
from random import Random

from assets.cookware.pot import POT_FLOOR
from core.motion import ease, key, scale_at
from core.primitives import arc, ball, tube
from core.timing import LAST
from effects.liquids import liquid
from effects.steam import steam


def sizzle(pan, start, end, z):
    rng = Random(405)
    for i in range(23):
        a, radius = rng.uniform(-.13, 3.95), rng.uniform(2, 7.8)
        bubble = liquid(ball('Sizzle', (radius*cos(a), radius*sin(a), z), (.31, .31, .21),
                             '#fff1aa', pan))
        scale_at(bubble, 1, (0,)*3)
        for f in range(start+i%13, end-10, 17):
            for k, size in ((f, 0), (f+8, rng.uniform(.53, 1.19)), (f+10, 0)):
                scale_at(bubble, k, (size,)*3)


def pan_juices(pan, bed):
    glints = [liquid(tube('Juice glint', arc(r, a, a+length, 0), .09, '#ffe794', pan))
              for r, a, length in ((7.94, .46, .46), (7.53, 1.99, .76), (6.95, 2.86, .22), (6.4, 5.51, .5))]
    for f in range(45, LAST+1):
        spread = ease(f, 45, 88)
        depth = .78*ease(f, 45, 97)
        key(bed, f, (0, 0, POT_FLOOR+depth/2))
        scale_at(bed, f, (spread, spread, depth/.78))
        for i, glint in enumerate(glints):
            key(glint, f, (0, 0, POT_FLOOR+depth+.04), (0, 0, .12*sin(f*.14+i)))
            size = spread*(1-ease(f, 94, LAST))
            scale_at(glint, f, (size,)*3)


def pan_steam(pan, *, warming):
    for x, y, h in ((-4.9, 5.4, 6.32), (-1.71, 6.3, 7.56)):
        vapour = steam(pan, x, y, 6.07, h, x)
        if warming:
            scale_at(vapour, 56, (0,)*3)
            scale_at(vapour, 92, (1,)*3)
