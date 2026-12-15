"""Season and gently braise a pot of beef; reduce uncovered before the final seasoning."""

from math import cos, pi, sin, tau
from random import Random

from assets.appliances.hob import Heat, hob
from assets.cookware.glass_lid import SEAT, glass_lid
from assets.cookware.pot import stockpot
from assets.ingredients.allspice import berry
from assets.ingredients.board_cuts import vegetable_round
from assets.ingredients.herbs import bay_leaf
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.simmer import ripple, simmer
from effects.steam import steam
from operations.braise_pour import BROTH, MEAT_TOP, WATERLINE, broth, cooked_onions
from operations.chuck_batches import STEP, load
from operations.dry_teaspoon import season_by_spoon
from operations.grind_pepper import grind
from operations.pea_stock import _cover
from operations.slide import slide
from operations.spoon_work import stirring_spoon
from operations.stir_fry import feed_board

COVERED = MEAT_TOP-.04
STEW = '#a64c21'
THICK = '#833a1d'
REDUCED = MEAT_TOP-.70
TURN = 3.58


def _spices(pot, *, adding):
    leaf = bay_leaf(pot, (0, 2.24, MEAT_TOP+.085), .03)
    nuts = [berry(pot) for _ in range(2)]
    for i, nut in enumerate(nuts):
        nut.location = ((1 if i else -1)*3.85, -.64, MEAT_TOP+.012)
    for i, item in enumerate([*nuts, leaf]):
        item['inside'] = pot['wall']
        if adding:
            x, y, z = item.location
            for f in range(1, 23):
                drop = 1-ease(f, 1+4*i, 11+5*i)
                key(item, f, (x, y, z+31*drop), (drop*.46, 0, drop*1.7+.03))


def _seats():
    seats = sorted((6.03*cos(tau*i/9), 6.03*sin(tau*i/9)) for i in range(9))
    for col in range(3):
        for row, (x, y) in enumerate(sorted(seats[col*3:col*3+3], key=lambda xy: xy[1])):
            i = col*3+row
            yield x+.41*cos(5.56*i), y+.42*sin(2.27*i), 1.02+.103*(i+.5)


def _carrots(pot, *, adding):
    # Keep neighbouring rounds together in pairs as they leave the board.
    if adding:
        poses = feed_board(None, 36, 61, approach=21, height=13, travel=10.4)
    for i, (x, y, radius) in enumerate(_seats()):
        pair = group('Two carrot rounds', (x, y, MEAT_TOP+.012), pot)
        pair['body'] = pair.name
        pair['inside'] = pot['wall']
        for k in range(2):
            coin = vegetable_round((.26*k*cos(i), -radius, .55+1.1*k), i, leek=False)
            coin.parent = pair
            coin.rotation_euler.x = -pi/2
        if adding:
            col, row = divmod(i, 3)
            slide(pair, poses, 36+10*col+row*3, 2.5+col*4.3, (row-1)*3.81,
                  .028, 0, (x, y, MEAT_TOP+.012), 0, 2.07)


def _casserole(*, adding=False, turning=False):
    pot = stockpot(0)
    solids = group('Stew ingredients', parent=pot)
    solids['wall'] = pot['wall']
    load(solids)
    cooked_onions(solids)
    _spices(solids, adding=adding)
    _carrots(solids, adding=adding)
    for f in FRAMES:
        amount = ease(f, 42, 70) if turning else 0 if adding else 1
        key(solids, f, rot=(0, 0, TURN*amount))
    return pot


def _simmer(pot, level, color, covered):
    surface = broth(pot, color, level)
    simmer(surface, gentle=True)
    for i, site in enumerate(((-1.3, .04), (1.11, 1.56), (.17, -.08))):
        ripple(surface, site, 23+17*i, .83, 13)
    for i, x in enumerate((-3.9, 2.34)):
        vapor = steam(surface, x, 3.7, .05, 9.41, i*3.1)
        for f in FRAMES:
            scale_at(vapor, f, (1-covered(f),)*3)


def _spots(count, angle):
    """Land on the exposed beef, not in the seams, on the leaf or on earlier grains."""
    rng = Random(631)
    spots = [(-3.85, -.64), (3.85, -.64)]
    carrots = tuple(_seats())
    for _ in range(5000):
        x, y = rng.uniform(-4, 4), rng.uniform(-4, 4)
        if max(abs((abs(q)%STEP)-STEP/2) for q in (x, y)) > 1.02:
            continue
        if (abs(x) < 3 and y > .8) or x*x+y*y > 4.12**2:
            continue
        if any((x-a)**2+(y-b)**2 < (r+.51)**2 for a, b, r in carrots):
            continue
        if any((x-a)**2+(y-b)**2 < .75**2 for a, b in spots):
            continue
        spots.append((x, y))
        if len(spots) == count+2:
            return [(x*cos(angle)-y*sin(angle), x*sin(angle)+y*cos(angle)) for x, y in spots[2:]]
    raise ValueError('Not enough exposed beef for seasoning')


def _dose(spots, height):
    ordered = sorted(spots, key=lambda p: p[1])
    return [(*p, MEAT_TOP+height) for i in range(0, len(spots), 3) for p in sorted(ordered[i:i+3])]


def add_spices(view):
    pot = _casserole(adding=True)
    broth(pot, BROTH, lambda f: WATERLINE+(COVERED-WATERLINE)*ease(f, 45, 70))
    season_by_spoon(pot, _dose(_spots(12, 0), .315), 87, dissolve=105)
    steam(pot, -3.5, 3.81, .35, 7.72, 1)
    camera((4.25, 0, 5.2), 51, 53 if view == 'main' else 64, 4)


def braise(view):
    pot = _casserole(turning=True)
    hob(pot, Heat.TO_LOW)

    def opening(f):
        return 1-ease(f, 1, 19)+ease(f, 25, 39)-ease(f, 75, 91)

    lid = glass_lid()
    for f in FRAMES:
        t = opening(f)
        reach = ease(t, .21, 1)
        key(lid, f, (-35*reach, 0, SEAT+6.6*t), (0, -.61*reach, 0))
    spoon = stirring_spoon(42, 70, height=1.48, path=(1.34, 1.34), turns=TURN/tau,
                           retreat=(.28, 12.6))
    # Align the paddle with the free space in front of the bay leaf.
    pivot = group('Stirring lane')
    spoon.parent = pivot
    pivot.rotation_euler.z = -.68
    for f in FRAMES:
        off = 1-ease(f, 23, 34)+ease(f, 76, 85)
        key(pivot, f, (36*off, 0, 0))
    _simmer(pot, lambda f: COVERED+.57*ease(f, 1, 24),
            tint(STEW, [(16, BROTH), (93, STEW)]), lambda f: 1-opening(f))
    camera((4.85, 0, 2.45), 48, 52 if view == 'main' else 63)


def reduce(view):
    pot = _casserole()
    hob(pot, Heat.LOW)
    _cover(False)
    _simmer(pot, lambda f: COVERED+.57+(REDUCED-COVERED-.57)*ease(f, 27, 98),
            tint(THICK, [(30, STEW), (97, THICK)]), lambda f: 1-ease(f, 1, 27))
    camera((0, 0, -.77), 42, 57 if view == 'main' else 68)


def finish_stew(view):
    pot = _casserole()
    _simmer(pot, lambda _: REDUCED, THICK, lambda _: 0)
    sites = _spots(27, TURN)
    grind(pot, MEAT_TOP+.135, end=39, spots=sites[:9])
    season_by_spoon(pot, _dose(sites[9:18], .24), 54, herbs=True)
    season_by_spoon(pot, _dose(sites[18:], .32), 86, dissolve=105)
    camera((1.6, 0, 3.85), 47, 55 if view == 'main' else 66)
