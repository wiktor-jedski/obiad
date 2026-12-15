"""Wide-burner placement and shallow olive oil film."""

from math import sin

from assets.appliances.hob import Heat
from assets.cookware.paellera import FLOOR, OIL, oil_film, paellera
from core.camera import camera
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from effects.frying import pan_steam
from operations.oil import drizzle
from operations.preheat import skillet_hob


def on_heat(heat=Heat.MEDIUM, *, oil=True):
    pan = paellera()
    burner = skillet_hob(pan, heat)
    for child in burner.children:
        if child.type == 'EMPTY':
            child.location.x += 5
            child.location.y -= 2
    if oil:
        oil_film(pan)
    return pan


def heat_oil(view):
    pan = on_heat(Heat.TO_MEDIUM, oil=False)
    pool, glints = oil_film(pan)
    drizzle((3, 0, 16.5), lambda f: OIL, ripples=True)
    for f in FRAMES:
        spread = ease(f, 21, 71)**.5
        hot = ease(f, 45, 93)
        scale_at(pool, f, (spread, spread, 1))
        for i, glint in enumerate(glints):
            r = spread*(1+.029*hot*sin(i+.23*f))
            scale_at(glint, f, (r, r, 1))
            key(glint, f, rot=(0, 0, .13*hot*sin(.19*f+i)))
    pan_steam(pan, warming=True)
    camera((2.3, 0, FLOOR+4.4), 68 if view == 'main' else 77, 41 if view == 'main' else 58, 4)
