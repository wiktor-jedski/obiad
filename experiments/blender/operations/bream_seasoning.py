"""Pick up seasoned oil; work the brush down each flank and into each pocket."""

from math import sin
from random import Random

from assets.cookware.board import board
from assets.cookware.saucer import saucer
from assets.ingredients.gilthead import bream, surface
from assets.ingredients.seasoning import peppercorn, salt_crystal
from assets.utensils.pastry_brush import pastry_brush
from core.camera import camera
from core.materials import finish
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, box, cyl
from core.timing import FRAMES
from effects.liquids import liquid
from operations.bream_prep import LANES
from operations.oil import GOLD


def _stroke(f, inside):
    if inside:
        return .39-5.22*ease(f, 35, 44), -2.76
    return -6+12.7*ease(f, 14, 28), .45+.6*sin(.86*f)


def seasoned(i, parent=None, *, applying=False, state='oiled'):
    fish = bream(parent, state=state)
    rng = Random(541+i)
    oil = finish('Oil sheen', '#ebab37' if state != 'baked' else '#c67726', .15)
    for inside, first, last in ((False, 14, 28), (True, 35, 44)):
        for f in range(first, last+1):
            x, y = _stroke(f, inside)
            dab = liquid(ball('Oil stroke', (x, y, surface(x, y)), (.48, .23, .066), oil, fish))
            if applying:
                scale_at(dab, f+i*50-1, (0,)*3)
                scale_at(dab, f+i*50+1, (1,)*3)
            for k, color in enumerate(('#fffdf3', '#332221')):
                u = x+rng.uniform(-.24, .24)
                v = y+(-1 if k else 1)*rng.uniform(.26, .44)
                grain = box('Sea salt' if not k else 'Cracked pepper', (u, v, surface(u, v)+.065),
                            (.19, .21, .145), color, .034, fish, (.16, .15, f))
                if applying:
                    # The flecks become visible as the bristle bundle clears them.
                    clear = next((t for t in range(f+1, last+1)
                                  if abs(_stroke(t, inside)[0]-u) > .65), last+1)
                    hidden_at(grain, clear+i*50-1, True)
                    hidden_at(grain, clear+i*50, False)
    return fish


def season(view):
    board()
    dish = saucer((13, 0, 0))
    pool = liquid(cyl('Seasoned oil', (0, 0, .41), 3.32, .82, GOLD, .07, dish))
    for j in range(12):
        u, v = 2.45*sin(j*2.4), 2.45*sin(j*2.4+1.57)
        loc = u, v, .77
        grain = peppercorn(dish, loc) if j%2 else salt_crystal(dish, loc, j)
        for f, z in ((4, 1.15), (9, .86), (54, .86), (59, .71)):
            key(grain, f, (u, v, z))
    for f, depth in ((4, .82), (9, .5), (54, .5), (59, .18)):
        key(pool, f, (0, 0, .41+depth/2))
        scale_at(pool, f, (1, 1, depth/.82))
    brush = pastry_brush()
    for i, lane in enumerate(LANES):
        fish = seasoned(i, applying=True)
        fish.location = (-4, lane, 0)
        for f in FRAMES:
            if f > 50 and not i or f <= 50 and i:
                continue
            t = f-50*i
            pocket = t >= 32
            x, y = _stroke(t, pocket)
            z = max(surface(x+a, y+b) for a, b in ((.41, 0), (-.41, 0), (0, .41), (0, -.41)))
            move = ease(t, 7, 13)-ease(t, 46, 50)
            shift = ease(t, 28, 35)
            if 28 < t < 35:
                a, b = _stroke(28, False)
                x, y = a+(.39-a)*shift, b+(-2.76-b)*shift
            lift = ease(t, 5, 9)-ease(t, 12, 14)+ease(t, 28, 31)-ease(t, 32, 35)+ease(t, 44, 47)
            if t < 5:
                lift += 1-ease(t, 1, 4)
            key(brush, f, (13+(x-17)*move, (lane+y)*move, .48+(z-.48)*move+5.9*lift))
    camera((0, 1.7, 4.6), 50, 54 if view == 'main' else 68, 3)
