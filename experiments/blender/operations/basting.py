"""Add boiling water beside the meat, then trail oil along its ridges."""

from math import sin

from assets.cookware.roaster import roaster
from assets.ingredients.braise import LEVEL, TOP, braise, jus, layers, onion_bed, seat
from assets.ingredients.ribs import HALF, LABELS, ridge
from core.camera import camera
from core.materials import finish, tint
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import group, tube
from core.timing import FRAMES
from effects.liquids import liquid
from effects.steam import steam
from operations.cover import jug_pour
from operations.oil import GOLD, drizzle


def _vapour(dish, start=None):
    for x, y in ((-8, 3.8), (-3.1, 4.7), (7.4, 3.9)):
        plume = steam(dish, x, y, 8.6, 6+sin(x), x)
        if start:
            scale_at(plume, start, (0,)*3)
            scale_at(plume, start+28, (1,)*3)


def add_boiling_water(view):
    dish = roaster()
    layers(dish)
    onion_bed(dish)
    pool = jus(dish)
    pool.active_material = tint(WATER, [(30, WATER), (86, '#d79a4c')])
    floor = .67

    def level(f):
        return floor+(LEVEL-floor)*ease(f, 26, 87)

    for f in FRAMES:
        amount = ease(f, 26, 87)
        key(pool, f, (0, 0, floor*(1-amount)))
        scale_at(pool, f, (amount**.22, amount**.22, amount))
    jug = jug_pour((3.1, -.74, 20.8), level, contact=49.15, width=.74)
    # The column above the mouth stays vertical while the lip tips down.
    air = group('Above jug', (-2.4, 0, 0), jug)
    air.constraints.new('COPY_ROTATION').target = dish
    for i, x in enumerate((-1.4, .55)):
        plume = steam(air, x, i, 0, 5.2, x)
        scale_at(plume, 56, (1,)*3)
        scale_at(plume, 82, (0,)*3)
    _vapour(dish, 32)
    camera((3, 0, 12.5), 50, 49)


def _top(x, y):
    # The exposed meat faces point upwards after a half turn about Y.
    name = 'B' if x < 0 else 'D'
    cx, cy, _ = seat(name)
    if abs(cx-x)>5.1:
        return TOP-HALF
    h, _ = ridge(LABELS.index(name), cx-x, y-cy)
    return TOP+h


def oil_racks(view):
    dish = roaster()
    braise(dish, roasted=False)
    _vapour(dish)
    travel, span, start, end, flight = 5.6, 20, 16, 73, 5
    oil = finish('Olive oil', GOLD, .21)

    def impact(f):
        t = ease(f-flight, start, end)-.5
        return _top(span*t, travel*t)

    drizzle((3, 0, 20.4), impact, start=start, end=end, flight=flight, width=.45,
            travel=travel, travel_x=span, color=oil)
    # Two distinct runs follow the contact point. Leave the slot between
    # pieces open: surplus oil there drains to the cooking liquid below.
    for lo, hi in ((-10, -.81), (.81, 10)):
        points = []
        for i in range(65):
            x = lo+(hi-lo)*i/64
            y = travel*x/span
            points.append((x, y, _top(x, y)+.005))
        run = liquid(tube('Oil trail', points, .215, oil, dish))
        for f in range(start+flight, end+flight+1):
            x = span*(ease(f-flight, start, end)-.5)
            run.data.bevel_factor_end = max(0, min(1, (x-lo)/(hi-lo)))
            run.data.keyframe_insert('bevel_factor_end', frame=f)
    camera((6.8, 0, 12), 56, 47)
