"""Heat oil in a pan, optionally pouring it from a cruet."""

from math import pi, radians, sin

from assets.cookware.pot import POT_FLOOR
from assets.utensils.oil_cruet import oil_cruet
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, tube
from core.timing import FRAMES
from effects.liquids import liquid
from operations.pour import flow

GOLD = '#eba521'
SURFACE = .655


def oil(pan, *, origin=None):
    """Use a ready hot pool unless a spout position is supplied."""
    pour = origin is not None

    def height(f):
        return POT_FLOOR+(SURFACE-POT_FLOOR)*ease(f, 20, 72) if pour else SURFACE

    oil_mat = finish('Warm oil', GOLD, .22)
    pool = liquid(cyl('Oil in pan', (0, 0, 0), 8.54, 1, oil_mat, .095, pan, n=96))
    glints = [liquid(tube('Oil glint', arc(r, start, start+length, 0), .104, '#fff3a4', pan))
              for r, start, length in ((7.43, 2.17, .66), (7.2, 1.88, .18), (6.72, .11, .38), (5.7, 4.9, .51))]
    for f in FRAMES:
        growth = ease(f, 20, 78)**.5 if pour else 1
        hot = ease(f, 44, 86) if pour else 1
        h = height(f)
        key(pool, f, (0, 0, (h+POT_FLOOR)/2))
        scale_at(pool, f, (growth, growth, h-POT_FLOOR))
        for i, glint in enumerate(glints):
            key(glint, f, (0, 0, h+.025), (0, 0, hot*.09*sin(i+f*.23)))
            size = growth*(1+hot*.037*sin(i+f*.21))
            scale_at(glint, f, (size, size, size*.64))
    if pour:
        drizzle(origin, height, color=oil_mat, ripples=True)


def drizzle(origin, height, *, start=16, end=63, flight=5, width=.67, travel=0., travel_x=0.,
            color=GOLD, ripples=False):
    """Sweep the cruet over a surface. The stream lands 3 cm left of the spout."""
    def spout(f):
        t = ease(f, start, end)-.5
        x, y, z = origin
        return x+travel_x*t, y+travel*t, z

    bottle = oil_cruet()
    angles = {}
    for f in FRAMES:
        reach, leave = ease(f, 1, start), ease(f, end, 98)
        angle = radians(87*reach + 23*ease(f, start, end) - 110*leave)
        x, y, z = spout(f)
        key(bottle, f, (x+15.3*(1-reach+leave), y+4.4*(1-reach+leave),
                        z+2.48*(1-reach+leave)), (0, -angle, 0))
        if start <= f <= end:
            angles[f] = pi/2
    flow('Oil stream', color, spout, -3., height, width, angles, flight, ripples=ripples)
    return bottle
