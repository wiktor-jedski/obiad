"""Heat clarified butter by the tablespoon; retain the browned fond between batches."""

from math import cos, sin
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.butter import GOLD
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from operations.butter import butter_film
from operations.preheat import skillet_hob
from operations.spice_mix import add_spoonful, pour_tablespoon


def fry_pan(heat, *, fond=True):
    pan = skillet()
    pan.rotation_euler.z = 1.17
    skillet_hob(pan, heat)
    if fond:
        rng = Random(31)
        for i in range(49):
            r, a = rng.uniform(2, 13.8), rng.random()*6.28
            residue = ball('Browned fond', (r*cos(a), r*sin(a), FLOOR),
                           (rng.uniform(.24, .93), .21, .075), '#874222' if i%2 else '#b46127',
                           pan, (0, 0, a))
            residue['role'] = 'soft'
    return pan


def heat_ghee(view, *, with_oil=False):
    pan = fry_pan(Heat.TO_HIGH if with_oil else Heat.TO_MEDIUM, fond=not with_oil)
    pool, glints = butter_film(pan)
    release = 59 if with_oil else 23

    def level(f):
        return FLOOR+.035*ease(f, 18, 35)

    if with_oil:
        pour_tablespoon('Oil', GOLD, (0, 2.35, 13.8), level, 13, 30)
    add_spoonful(None, 'Clarified butter', '#ffdb68', 0, 0, release, FLOOR+.055, 96)
    for f in FRAMES:
        melt = ease(f, release+9, 97)
        amount = .5*(melt+ease(f, 18, 35)) if with_oil else melt
        radius = amount**.5
        key(pool, f, (0, 0, FLOOR+.035*amount))
        scale_at(pool, f, (radius, radius, amount))
        for i, glint in enumerate(glints):
            scale_at(glint, f, (radius, radius, radius))
            key(glint, f, rot=(0, 0, .1*sin(f*.23+i)))
    sizzle(pan, 64, 106, FLOOR+.09)
    pan_steam(pan, warming=True)
    camera((-.9, 1, 3.18), 63, 43 if view == 'main' else 56)
