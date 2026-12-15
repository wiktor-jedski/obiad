"""Preheat and brush thin film on a shallow pan, or start with a melting pat."""

from math import cos, sin, tau

from assets.appliances.hob import Heat
from assets.cookware.crepe_pan import FLOOR, crepe_pan
from assets.cookware.saucer import saucer
from assets.utensils.pastry_brush import pastry_brush
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, lathe, tube
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.liquids import liquid
from operations.french_toast import COUNTER
from operations.melt import melt_butter
from operations.oil import GOLD
from operations.preheat import skillet_hob

HANDLE = -.89
FILM = .012
BASE = FLOOR+FILM


def warm_pan(diameter, heat=Heat.MEDIUM):
    pan = crepe_pan(diameter)
    pan.rotation_euler.z = HANDLE
    skillet_hob(pan, heat)
    return pan


def oil_film(pan, radius, stroke=None):
    oil = finish('Thin oil sheen', '#815722', .22)
    pool = liquid(cyl('Brushed oil', (0, 0, FLOOR+FILM/2), radius, FILM, oil, parent=pan, n=96))
    glints = [liquid(tube('Oil streak', arc(radius-.34, a, a+.43, BASE), .049, '#ffd88a', pan))
              for a in (.12, 1.53, 2.75, 4.77)]
    if stroke:
        start, end = stroke
        for f in range(start, end+1):
            spread = ease(f, start, end)
            scale_at(pool, f, (spread, spread, 1))
            for i, glint in enumerate(glints):
                scale_at(glint, f, (spread, spread, 1))
                key(glint, f, rot=(0, 0, .54*spread+.07*sin(i+f*.23)))


def _brush(pan, radius, *, butter):
    if butter:
        pool = melt_butter(pan, FLOOR, 3.8, 1, 33, tbsp=.22)
        # The brush takes the melted fat outwards, not a second dose.
        for f in range(34, 56):
            left = 1-ease(f, 34, 55)
            scale_at(pool, f, (left, left, 1))
        for glint in pan.children:
            if glint.name.startswith('Butter glint'):
                scale_at(glint, 55, (0, 0, 0))
        x = 0
    else:
        x = -radius-9.2
        tray = saucer((x, 0, COUNTER))
        puddle = liquid(lathe('Vegetable oil', [(0, 0), (3.32, 0), (3.49, .19), (0, .19)],
                              GOLD, (0, 0, .412), tray))
        for f in range(10, 19):
            left = 1-.93*ease(f, 10, 18)
            scale_at(puddle, f, (left**.42, left**.42, left**.16))
    begin, end = (35, 95) if butter else (34, 94)
    oil_film(pan, radius, (begin, end))
    brush = pastry_brush(wide=True)
    for f in FRAMES:
        move = ease(f, 15, 29)
        if butter:
            h = 6.7*(1-ease(f, 21, begin))
        else:
            h = (COUNTER+.47-FLOOR+2.35*(1-ease(f, 3, 10)))*(1-move)
            h += 5.76*(ease(f, 10, 16)-ease(f, 27, begin))
        t = ease(f, begin, end)
        a, r = 3.14*tau*t, (radius-1.91)*t
        key(brush, f, (x*(1-move)+r*cos(a), r*sin(a), FLOOR+.012+h+4.4*ease(f, end, 105)),
            (0, 0, a+tau/4))


def heat(view, *, diameter, oil=False, butter=False):
    pan = warm_pan(diameter, Heat.MEDIUM if butter else Heat.TO_MEDIUM)
    if oil or butter:
        _brush(pan, diameter/2-1.77, butter=butter)
    else:
        for f in range(1, 29):
            reach = 1-ease(f, 2, 28)
            key(pan, f, (-7.2*reach, -1.6*reach, 6.2*reach), (0, -.13*reach, HANDLE-.32*reach))
    pan_steam(pan, warming=True)
    high = view != 'main'
    camera((.7 if oil else 2.1, 2.5, 5 if butter else 2.8),
           (61 if oil or butter else 55)+(6 if high else 0), 54 if high else 39)
