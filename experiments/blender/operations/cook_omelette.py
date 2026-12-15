"""Spread the eggs by rolling the pan, then toss the set sheet and catch the other face."""

from math import atan, cos, pi, sin, tau

from assets.appliances.hob import Heat
from assets.cookware.dipping_dish import FLOOR, INTERIOR, dipping_dish
from assets.cookware.skillet import hot_oil, skillet
from assets.ingredients.custard import LEVEL
from assets.ingredients.omelette import CENTRE, THICKNESS, omelette
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.liquids import horizontal_cut
from operations.beat_eggs import BEATEN
from operations.pour import flow, tip
from operations.preheat import skillet_hob


def egg_pan():
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    oil, glints = hot_oil(pan)
    oil.scale = (.5**.5, .5**.5, 1)
    for glint in glints:
        glint.scale = (.5**.5,)*3
    return pan


def pour_and_tilt(view):
    pan = egg_pan()
    dish = dipping_dish()
    lip = (3.17, 0, 10.4)
    r, h = INTERIOR[-1]
    plane = horizontal_cut('Beaten eggs', [(0, FLOOR), *INTERIOR, (0, h)], BEATEN, dish)
    angles = tip(dish, plane, INTERIOR, lip, atan((h-LEVEL)/r), 12, 41,
                 approach=1, retreat=(42, 60), offset=59)
    flow('Egg stream', BEATEN, lip, -3.17, lambda f: CENTRE+THICKNESS/2, 1.08, angles, 5)
    egg, _ = omelette(pan, stage='pour')
    egg['role'] = 'liquid'
    hidden_at(egg, 17, True)
    hidden_at(egg, 18, False)
    for f in FRAMES:
        pour = ease(f, 17, 46)
        tilt = ease(f, 46, 58)-ease(f, 80, 95)
        angle = tau*ease(f, 47, 94)
        lift = 2.45*(ease(f, 44, 56)-ease(f, 82, 98))
        key(pan, f, (0, -1.43*tilt, lift), (-.087*sin(angle)*tilt, .087*cos(angle)*tilt, 0))
        # The leading edge follows the low side; the film stays behind as it sets.
        t = ease(f, 47, 93)
        spread = .57*pour**.5+.43*t
        travel = 4.65*(1-t)*tilt
        thickness = 1+1.18*(1-t)
        key(egg, f, (travel*cos(angle), travel*sin(angle), CENTRE+THICKNESS/2*(thickness-1)))
        scale_at(egg, f, (spread, spread, thickness))
    pan_steam(pan, warming=True)
    camera((2.3, 5.5, 3.8), 64 if view == 'main' else 72, 42 if view == 'main' else 55, 35)


def toss_omelette(view):
    pan = egg_pan()
    egg, _ = omelette(stage='flip')
    egg['body'] = egg.name
    for f in FRAMES:
        # Two short shifts loosen the edge. Arrest the upwards thrust while the
        # disc continues on a parabola; lift again to cushion the catch.
        t = max(0., min(1., (f-30)/30))
        y = 2.6*(ease(f, 1, 10)-ease(f, 10, 19))-2.8*(ease(f, 18, 30)-ease(f, 30, 59))
        z = 3.2*(ease(f, 20, 30)-ease(f, 30, 43)+ease(f, 48, 60)-ease(f, 60, 76))
        key(pan, f, (0, y, z))
        drop = z if f < 30 or f > 60 else 3.2+64*t*(1-t)
        key(egg, f, (0, y, CENTRE+drop), (-pi*t, 0, 0))
    pan_steam(pan, warming=True)
    camera((0, 4.9, 6.9), 67 if view == 'main' else 73, 42 if view == 'main' else 56, 32)
