"""Sear in a shallow skillet, then layer meat on the prepared vegetable bed."""

from math import cos, pi, sin, tau
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.dutch_oven import dutch_oven
from assets.cookware.platter import FLOOR as PLATE_FLOOR
from assets.cookware.platter import platter
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.shank import LANES
from core.camera import camera
from core.motion import scale_at
from core.primitives import ball
from effects.frying import pan_steam, sizzle
from operations.preheat import skillet_hob
from operations.shank_carry import carry_shanks
from operations.soffritto import BED, vegetables


def fond(pan, searing=False):
    rng = Random(82)
    crumbs = []
    for i, (x, y) in enumerate(LANES):
        for k in range(10):
            a = tau*k/10
            r = rng.uniform(2.2, 5.32)
            bit = ball('Pan fond', (x+r*cos(a), y+r*sin(a), FLOOR+.08),
                       (rng.uniform(.38, 1.05), .32, .14), '#74321c', pan, (0, 0, a))
            bit['role'] = 'soft'
            if searing:
                start = 25+50*(i//2)
                scale_at(bit, start, (0,)*3)
                scale_at(bit, start+11, (1,)*3)
            crumbs.append(bit)
    return crumbs


def sear(view, *, transfer=False):
    pan = skillet()
    pan.location.x = -20 if transfer else 14
    pan.rotation_euler.z = pi/2 if transfer else -pi/2
    skillet_hob(pan, Heat.HIGH)
    hot_oil(pan)
    fond(pan, not transfer)
    sizzle(pan, 1 if transfer else 24, 106, FLOOR+.13)
    pan_steam(pan, warming=not transfer)
    if transfer:
        dish = dutch_oven()
        dish.location.x = 20
        vegetables(dish)
        carry_shanks((-20, FLOOR), (20, BED))
    else:
        platter('Floured platter', (-20, 0, 0))
        carry_shanks((-20, PLATE_FLOOR), (14, FLOOR), searing=True)
    camera((-5 if transfer else 5, 3, 10), 98 if transfer else 87, 42 if view == 'main' else 61)
