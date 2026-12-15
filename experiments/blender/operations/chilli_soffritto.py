"""Sweat diced aromatics in fresh oil with a spoon-tip pinch of chilli."""

from math import pi

from assets.appliances.hob import Heat
from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.cookware.skillet import FLOOR as SKILLET_FLOOR
from core.camera import camera
from core.motion import key, scale_at
from core.primitives import group
from effects.frying import pan_steam, sizzle
from operations.oil import drizzle
from operations.preheat import skillet_hob
from operations.render_fat import fat
from operations.seasoning import shake
from operations.spice_mix import add_spoonful
from operations.stir_fry import aromatics, sweep


def soffritto(pan, *, adding=False):
    root = group('Onion and garlic', (0, 0, FLOOR-SKILLET_FLOOR), pan)
    root.rotation_euler.z = pi
    layer = aromatics(root, adding=adding)
    if adding:
        add_spoonful(pan, 'Chilli flakes', '#d03a15', 0, 0, 47, FLOOR+.54, 100, powder=True)
        motion = group('Turner pass', parent=pan)
        sweep(motion, 64, 94, 4.4, angle=pi/2, depth=FLOOR+.15)
        key(motion, 99, (0, 0, 0))
        key(motion, 105, (0, 11, 0))
    return layer


def fry(view):
    pan = dutch_oven()
    skillet_hob(pan, Heat.MEDIUM)
    film = fat(pan, radius=12.4)
    key(film, 14, (0, -6.3, FLOOR+.035))
    key(film, 38, (0, 0, FLOOR+.035))
    scale_at(film, 14, (0, 0, 0))
    scale_at(film, 38, (1, 1, 1))
    bottle = drizzle((3, -6.3, 19.8), lambda f: FLOOR+.07, start=9, end=23, width=.43)
    return_oil = group('Withdraw oil')
    bottle.parent = return_oil
    key(return_oil, 23, (0, 0, 0))
    key(return_oil, 37, (34, -17, 0))
    soffritto(pan, adding=True)
    used = []
    rack = group('Seasoning station', parent=pan)
    rack['wall'] = pan['wall']
    key(rack, 35, (27, -8.6, 9.5))
    key(rack, 44, (4.5, -8.6, 9.5))
    for first, pepper in ((58, False), (83, True)):
        shake(rack, used, pepper=pepper, level=FLOOR+.74-9.5, first=first, duration=5)
    pan_steam(pan, warming=True)
    sizzle(pan, 32, 105, FLOOR+.14)
    camera((0, 2, 8), 63, 49 if view == 'main' else 61, 6)
