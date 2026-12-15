"""Spread a thin film of vegetable oil in concentric brush strokes."""

from math import cos, sin, tau

from assets.appliances.hob import Heat
from assets.cookware.saucer import saucer
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.utensils.pastry_brush import pastry_brush
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import lathe
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.liquids import liquid
from operations.french_toast import COUNTER
from operations.oil import GOLD
from operations.preheat import skillet_hob


def oiled_surface(pan, applying=False):
    pool, glints = hot_oil(pan)
    # About 15 ml over a 28 cm circle. Keep the specular streaks on its skin.
    pool.location.z = FLOOR+.012
    for glint in glints:
        glint.location.z = -.055
    if not applying:
        pool.scale = (.955, .955, .34)
        return
    for f in FRAMES:
        spread = ease(f, 32, 94)
        scale_at(pool, f, (.955*spread, .955*spread, .34))
        for glint in glints:
            scale_at(glint, f, (spread, spread, spread))


def brush_oil(view):
    pan = skillet()
    skillet_hob(pan, Heat.TO_MEDIUM)
    oiled_surface(pan, True)
    tray = saucer((-24, 0, COUNTER))
    puddle = liquid(lathe('Vegetable oil', [(0, 0), (3.32, 0), (3.74, .38), (0, .38)],
                          GOLD, (0, 0, .412), tray))
    brush = pastry_brush(wide=True)
    for f in FRAMES:
        pick = ease(f, 3, 10)
        lift = ease(f, 10, 17)-ease(f, 26, 33)
        move = ease(f, 15, 28)
        scale_at(puddle, f, (1, 1, 1-.95*ease(f, 10, 15)))
        progress = ease(f, 32, 94)
        a = 3.14*tau*progress
        r = 11.99*progress
        z = (COUNTER+.49+2.35*(1-pick))*(1-move)+FLOOR*move+6.32*lift+4.1*ease(f, 94, 105)
        key(brush, f, (-24*(1-move)+r*cos(a), r*sin(a), z), (0, 0, a+tau/4))
    pan_steam(pan, warming=True)
    camera((0, 4.7, 5.26), 69 if view == 'main' else 76, 35 if view == 'main' else 48, 2)
