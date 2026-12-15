"""Sweep the skillet's pouring lip across the meat and build up the braising liquid."""

from math import cos, hypot, pi, sin, tau
from random import Random

from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.cookware.platter import FLOOR as PLATE
from assets.cookware.platter import platter
from assets.cookware.skillet import skillet
from assets.ingredients.seasoning import peppercorn, salt_crystal
from assets.ingredients.shank import BRAISED, HALF, LANES, shank
from core.camera import camera
from core.materials import finish, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, box, cyl
from core.timing import FRAMES
from effects.liquids import liquid
from effects.steam import steam
from operations.braiser import (
    BROTH,
    GLOSS,
    LEVEL,
    TOP,
    bay,
    liquid_layer,
    loaded,
    wisps,
)
from operations.cover import jug_pour
from operations.crostini import frame_camera
from operations.pan_pour import from_pan
from operations.skillet_stock import REDUCED, TOMATO


def _tracking(view, *, serving=False, season=False):
    cam = camera((0, 0, 8), 93)
    for f in FRAMES:
        wide = 1-ease(f, 47 if season else 80, 62 if season else 103)
        peak = ease(f, 3, 10 if season else 23)-ease(f, 43 if season else 79, 54 if season else 95)
        x = (6 if season else 2)*(1-wide)-wide*(19 if serving else 24)+7*peak
        width = 60 if season else 54
        width += ((92 if serving else 104)-width)*wide
        y = 4.7*peak*(1-2*ease(f, 43, 56)) if serving else 0
        frame_camera(cam, f, (x, y, 4+12*peak), width,
                     (49 if view == 'main' else 64)+peak*3)


def glaze(parent, x, y, top, color, start, *, rich=False):
    """The jus spreads from the impact point and runs down the facing side."""
    size = .83 if rich else .68
    pool = liquid(ball('Sauce glaze', (x, y, top-.026), (3.37*size, 2.26*size, .23), color, parent))
    scale_at(pool, start, (0,)*3)
    scale_at(pool, start+9, (1,)*3)
    for i, dx in enumerate((-.8, .76)):
        length = 2.6+.44*sin(3*x+i)
        trail = liquid(ball('Run of jus', (x+dx, y, top-.01), (.48*size, length, .17), color, parent))
        for f in range(start, start+13):
            t = ease(f, start+i, start+12)
            key(trail, f, (x+dx*t, y-1.91*t, top-.01))
            scale_at(trail, f, (t, t, t))


def sauce_over(view, *, serving=False):
    start, end = 20, 79
    color = finish('Reduced jus', GLOSS if serving else REDUCED, .19)
    if serving:
        source = dutch_oven()
        target = platter('Serving platter', (0, 0, 0))
        top = PLATE+2*HALF
        for i, (x, y) in enumerate(LANES):
            piece = shank(i, (x, y, PLATE+HALF), BRAISED, parent=target, tied=False)
            piece.rotation_euler.y = -pi
        pool = liquid(cyl('Platter sauce', (0, 0, PLATE+.12), 12, .24, color, .1, target, n=96))
        scale_at(pool, start+6, (0,)*3)
        scale_at(pool, end+10, (1, 1.12, 1))
        for i in range(34):
            a = tau*i/34
            r = 9+2.55*sin(i*7.26)
            color_bit = ('#d9762a', '#d2a153', '#909442')[i%3]
            fleck = liquid(box('Soffritto in jus', (0, 0, PLATE+.225), (.67, .56, .26),
                               color_bit, .094, pool, (0, 0, a)))
            fleck.location = (r*cos(a), r*sin(a), .11)
        for x in (-7.17, 4.9):
            steam(target, x, 4.7, top, 8, x)
    else:
        source = skillet()
        target = dutch_oven()
        loaded(target)
        top = TOP
        liquid_layer(target, lambda f: FLOOR+.14+.24*ease(f, start+5, end+5), color)
    stops = [LANES[i] for i in (0, 1, 3, 2)]
    for i, (x, y) in enumerate(stops):
        glaze(target, x, y, top, color, 25+17*i, rich=serving)

    def impact(f):
        x, y = stops[0]
        for i, (u, v) in enumerate(stops[1:]):
            t = ease(f, 26+17*i, 39+17*i)
            x, y = x+(u-x)*t, y+(v-y)*t
        return x, y

    def level(f):
        x, y = impact(f-5)
        d = min(hypot(x-u, y-v) for u, v in LANES)
        return top-(top-1)*ease(d, 4.37, 5.1)

    from_pan(source, 'Hot sauce' if serving else 'Reduced wine', color, 382 if serving else 120,
             impact, level, start, end, width=1.16 if serving else .79)
    _tracking(view, serving=serving)


def _pinches(target):
    rng = Random(485)
    for i in range(48):
        lane = i%4
        x, y = LANES[lane]
        a, r = tau*(i//4)/12, rng.uniform(2.56, 3.38)
        x, y = x+r*cos(a), y+r*sin(a)
        release = 49+i//2
        if i < 24:
            grain = box('Dried thyme', (0, 0, 0), (.67, .23, .18), '#608038', .08, target, (0, 0, a))
            z = TOP+.08
        elif i < 36:
            grain = peppercorn(target, (0, 0, 0))
            z = TOP+.204
        else:
            grain = salt_crystal(target, (0, 0, 0), i)
            z = TOP+.31
        grain['body'] = grain.name
        grain['inside'] = target['wall']
        hidden_at(grain, release-1, True)
        hidden_at(grain, release, False)
        for f in range(release, release+14):
            t = (f-release)/13
            key(grain, f, (x*(.58+.42*t), y*(.76+.24*t), z+40*(1-t*t)+91*(1-t)**5))


def add_broth(view):
    target = dutch_oven()
    loaded(target)
    initial = FLOOR+.38
    stock = tint(BROTH, [(16, REDUCED), (37, TOMATO), (92, BROTH)])

    def level(f):
        return initial+(3.17-initial)*ease(f, 17, 42)+(LEVEL-3.17)*ease(f, 75, 96)

    surface = liquid_layer(target, level, stock)
    from_pan(skillet(), 'Tomato stock', TOMATO, 549, lambda f: (0, 0), level, 12, 37, width=1.12)
    _pinches(target)
    bay(surface, adding=True)
    jug_pour((14.56, -.37, 18.1), level, start=70, end=91, contact=29, approach=53, offset=25, width=.78)
    wisps(surface, start=25)
    _tracking(view, season=True)
