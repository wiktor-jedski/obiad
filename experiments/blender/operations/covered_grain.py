"""Pour a half-litre, seat the vented cover, and let the grains take up the water."""

from math import atan, cos, pi, sin, sqrt
from random import Random

from assets.appliances.hob import Heat
from assets.containers.measuring_jug import DEPTH, RADIUS, measuring_jug
from assets.cookware.glass_lid import SEAT, glass_lid
from assets.cookware.pot import POT_FLOOR
from assets.ingredients import lentils
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import ball, group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid
from effects.steam import steam
from operations.boil import water_surface
from operations.grain_pan import CREAMY, THIN, TOAST, bed, grain_pot
from operations.pour import flow, tip

WET = THIN+500/(pi*8.96**2)
COOKED_LENTILS, COOKED_RICE = 2.44, 2.06
PARTIAL = 1.64


def _half_litre(lip, level):
    # The standard jug holds 483 ml to its lip. Use the same design in the
    # next size up, allowing headroom above an actual 500 ml charge.
    jug = measuring_jug()
    size = 1.05
    jug.scale = (size,)*3
    radius, depth = RADIUS*size, DEPTH*size
    inside = [(radius, -depth), (radius, 0)]
    plane = horizontal_cut('Jug water', [(0, -DEPTH), (RADIUS, -DEPTH), (RADIUS, 0), (0, 0)], WATER, jug)
    contact = atan((depth-500/(pi*radius**2))/radius)
    angles = tip(jug, plane, inside, lip, contact, 12, 49, approach=1, retreat=(54, 68), offset=8.1)
    jug.parent = group('Return jug')
    key(jug.parent, 55, (0, 0, 0))
    key(jug.parent, 71, (22, 0, 0))
    flow('Water jet', WATER, lip, -3.1, level, 1.03, angles, 5, highlight='#b0e6f4')


def _cover(pan, *, placing=False, resting=False):
    lid = glass_lid()
    lid.parent = pan
    # Clear rather than frosted glass keeps the change in water level
    # readable through the two glass faces and the water itself.
    dome = next(part for part in lid.children if part.name == 'Glass dome')
    dome.active_material = translucent('Clear cover', '#b9e3eb', .085)
    plume = steam(lid, -4.21, 3.1, 2.03, 11.24, .52)
    for f in FRAMES:
        rise = 1-ease(f, 62, 80) if placing else 0
        offset = 1-ease(f, 51, 72) if placing else 0
        key(lid, f, (-34*offset, 0, SEAT+6.32*rise), (0, .28*rise, 0))
        if placing:
            hot = ease(f, 77, 99)
        elif resting:
            hot = .54*(1-ease(f, 10, 89))
        else:
            hot = 1-.46*ease(f, 22, 75)
        scale_at(plume, f, (hot,)*3)
    # Condensation beads follow the three facets of the inner dome.
    rng = Random(147)
    glass = translucent('Condensation', '#b5e3eb', .65)
    for i in range(27):
        a, radius = i*2.39, sqrt(rng.uniform(14, 62))
        z = 1.22-(radius-6.8)*(.56 if radius > 6.8 else .21)
        r = rng.uniform(.099, .219)
        drop = liquid(ball('Condensation', (radius*cos(a), radius*sin(a), z), (r, r, r*1.14), glass, lid))
        if placing:
            scale_at(drop, 74+i%9, (0,)*3)
            scale_at(drop, 93+i%12, (1,)*3)
        elif resting:
            scale_at(drop, 9+i, (1,)*3)
            scale_at(drop, 76+i, (0,)*3)


def cover(view, *, pulses=False):
    pan = grain_pot(-3, pulses=pulses)
    bed(pan, THIN, lentils.TOASTED if pulses else TOAST, pulses=pulses, radius=7.61)

    def level(f):
        start = POT_FLOOR+.03
        return start+(THIN-start)*ease(f, 17, 26)+(WET-THIN)*ease(f, 17, 54)

    top = water_surface(pan, level, start=74, stop=106, covered=True)
    for f in (1, 17, 30):
        scale_at(top, f, (ease(f, 17, 30),)*3)
    _half_litre((.1, 0, 16.91), lambda f: max(THIN+.11, level(f)))
    _cover(pan, placing=True)
    camera((.93, 0, 7.04), 44, 53 if view == 'main' else 68)


def absorb(view, *, pulses=False, resting=False):
    pan = grain_pot(0, Heat.TO_OFF if resting else Heat.TO_LOW, pulses=pulses)
    begin = PARTIAL if resting else THIN
    finish = COOKED_LENTILS if pulses else COOKED_RICE if resting else PARTIAL
    start_level = PARTIAL+.46 if resting else WET
    end_level = finish-.35 if pulses or resting else PARTIAL+.46
    initial = None if resting else lentils.TOASTED if pulses else TOAST

    def surface(f):
        return begin+(finish-begin)*ease(f, 11, 99)

    def water(f):
        return start_level+(end_level-start_level)*ease(f, 11, 99)

    bed(pan, surface, lentils.COOKED if pulses else CREAMY, initial=initial, pulses=pulses)
    top = water_surface(pan, water, start=0, stop=13 if resting else 32, covered=True)
    if pulses or resting:
        scale_at(top, 52, (1,)*3)
        scale_at(top, 88, (0,)*3)
    _cover(pan, resting=resting)
    camera((4.41, -.43, 4.65), 39, 55 if view == 'main' else 71)
