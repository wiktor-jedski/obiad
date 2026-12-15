"""Spread butter on bakeware, or melt it over a hot plate."""

from math import cos, sin, sqrt

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.butter import GOLD, pat
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.timing import FRAMES, LAST
from effects.frying import pan_steam, sizzle
from operations.preheat import skillet_hob


def butter_film(pan):
    pool, glints = hot_oil(pan)
    pool.active_material = finish('Melted butter', GOLD, .21)
    pool.name = 'Butter pool'
    for glint in glints:
        glint.active_material = finish('Butter sheen', '#ffec9d', .24)
    return pool, glints


def melt(view):
    pan = skillet()
    pan.rotation_euler.z = 1.18
    skillet_hob(pan, Heat.TO_MEDIUM)
    pool, glints = butter_film(pan)
    butter = pat(pan, (0, 0, 0), (4.9, 3.8, 1.62))
    for f in FRAMES:
        melt = ease(f, 18, 94)
        size = (1-melt)**.28
        angle = 5.2*melt
        x = cos(angle)*3.3*(1-melt)
        y = sin(angle)*3.3*(1-melt)
        key(butter, f, (x, y, FLOOR+.81*size+.068*melt+7*(1-ease(f, 2, 15))), (0, 0, angle))
        scale_at(butter, f, (size, size, size))
        spread = sqrt(melt)
        key(pool, f, (x, y, FLOOR+.035))
        scale_at(pool, f, (spread, spread, 1))
        for glint in glints:
            key(glint, f, (x, y, 0))
            scale_at(glint, f, (spread,)*3)
    pan_steam(pan, warming=True)
    sizzle(pan, 50, LAST+1, FLOOR+.09)
    camera((0, 1, 2), 66, 42 if view == 'main' else 58)
