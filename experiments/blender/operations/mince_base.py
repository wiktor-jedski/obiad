"""A deep pan of onions and mince. Rebuild each layer at the last stir position."""

from math import cos, sin
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.dice import onion_dice
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import LAST
from effects.frying import sizzle
from effects.steam import steam
from operations.brown_mince import bed, fry
from operations.oil import GOLD
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.spice_mix import pour_tablespoon
from operations.stir_fry import feed_board, stir_layer
from operations.sweat_onion import FLESH, LAYERS, _sweat, _turn


def deep_pan(*, heating=False, steam_z=1.6):
    kitchen = group('Deep skillet station')
    pan = skillet(depth=6.5)
    pan.parent = kitchen
    pan.rotation_euler.z = 1.16
    kitchen['wall'] = pan['wall']
    skillet_hob(kitchen, Heat.TO_MEDIUM if heating else Heat.MEDIUM)
    pool, glints = hot_oil(kitchen)
    pool.active_material = translucent('Olive oil', GOLD, .39)
    if heating:
        def level(f):
            return FLOOR+.035*(ease(f, 9, 20)+ease(f, 22, 32))

        pour_tablespoon('Olive oil', GOLD, (-3, 5.1, 18.5), level, 4, 15)
        pour_tablespoon('Olive oil', GOLD, (3, -1.6, 18.5), level, 17, 27)
        for f in range(1, 44):
            radius = .7*ease(f, 9, 22)**.5+.3*ease(f, 22, 42)
            key(pool, f, (-3+3*ease(f, 20, 42), 2.75*(1-ease(f, 20, 42)), level(f)-.035))
            for obj in [pool, *glints]:
                scale_at(obj, f, (radius, radius, 1))
    for x, y in ((-6.7, 3.2), (-2.8, 4.65), (2.12, 4.42)):
        vapor = steam(kitchen, x, y, steam_z, 8.82, x)
        if heating:
            scale_at(vapor, 42, (0,)*3)
            scale_at(vapor, 83, (1,)*3)
    return kitchen


def _onions(pan, adding=False):
    onions = group('Soft onion', parent=pan)
    if adding:
        poses = feed_board(None, 40, 70, travel=13.4, height=8.9, approach=28)
        pulp = _sweat('#f6f7e9', FLESH)
        peel = _sweat('#e0e5c4', LAYERS)
    else:
        pulp = translucent('Soft flesh', FLESH, .55)
        peel = translucent('Soft layers', LAYERS, .55)
    rng = Random(839)
    for row in range(8):
        for col in range(7):
            piece = onion_dice(onions, pulp=pulp, peel=peel)
            x = (row-3.5)*2+rng.uniform(-.43, .43)
            y = (col-3)*2.34+rng.uniform(-.36, .36)
            yaw = rng.uniform(-1.5, 1.5)
            release = 40+row*4+col%3
            if adding:
                slide(piece, poses, release, 1.12+row*1.73, (col-3)*1.45, .56, 0,
                      (x, y, FLOOR+.56), yaw, clearance=.93)
            for f in range(release+10, LAST+1) if adding else (LAST,):
                a = (.015*(x*x+y*y)-4.5)*ease(f, max(64, release+10), 100)
                soft = ease(f, release+10, 101)
                h = 1-.49*soft
                key(piece, f, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), FLOOR+.56*h), (0, 0, yaw+a))
                scale_at(piece, f, (1-.08*soft, 1-.12*soft, h))
    return onions


def fry_onion(view):
    pan = deep_pan(heating=True, steam_z=.94)
    _onions(pan, adding=True)
    _turn()
    sizzle(pan, 43, LAST+1, .63)
    camera((0, .54, 4.67), 62 if view == 'main' else 66, 42 if view == 'main' else 56)


def mince_layer(pan, *, adding=False):
    onions = _onions(pan)
    if adding:
        stir_layer(onions, 50, 98, 3.88)
    else:
        onions.rotation_euler.z = 3.88
    make = fry if adding else bed
    pieces = make(pan, garlic=18, radius=12.4, floor=.62)
    return [onions, *pieces]


def fry_with_garlic(view):
    pan = deep_pan()
    mince_layer(pan, adding=True)
    camera((0, .54, 5.85), 65 if view == 'main' else 68, 40 if view == 'main' else 53)
