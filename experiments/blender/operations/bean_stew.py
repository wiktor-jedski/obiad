"""One covered braise across the hob, slow cooker and conventional oven."""

from math import pi

from assets.appliances.hob import Heat
from assets.appliances.oven import RACK, oven
from assets.cookware.dutch_oven import FLOOR, SEAT, dutch_oven, lid
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES
from effects.boil import rolling_boil
from effects.liquids import liquid
from effects.simmer import simmer
from effects.steam import steam
from operations.chilli_soffritto import soffritto
from operations.cover import jug_pour
from operations.crostini import frame_camera
from operations.load_braise import COVER, leaves, pulses, roast_cuts
from operations.preheat import skillet_hob


def contents(pan, level, *, cooking=False):
    soffritto(pan)
    roast_cuts(pan, adding=False)
    pulses(pan)
    leaves(pan, lambda f: max(COVER-.12, level(f)))
    surface = group('Stew surface', parent=pan)
    tint = translucent('Bean broth', '#67282b' if cooking else '#a7ccdb', .44 if cooking else .35)
    stock = liquid(cyl('Braising liquid', (0, 0, 0), 14.93, 1, tint, parent=pan, n=112))
    for a in (.54, 2.26, 3.32, 4.63):
        liquid(tube('Surface gleam', arc(13.71, a, a+.55, .03), .085, '#ffe4a0' if cooking else '#cbeafe', surface))
    for f in FRAMES:
        h = level(f)
        key(surface, f, (0, 0, h))
        key(stock, f, (0, 0, (h+FLOOR)/2))
        scale_at(stock, f, (1, 1, h-FLOOR))
    return surface


def _vapour(surface, *, start=1):
    for i, x in enumerate((-8.42, -3.1, 6.68)):
        ribbon = steam(surface, x, 6, 0, 9.5+i, 2*i)
        scale_at(ribbon, start, (0,)*3)
        scale_at(ribbon, start+17, (1,)*3)


def cover_with_water(view):
    pan = dutch_oven()
    skillet_hob(pan, Heat.MEDIUM)

    def level(f):
        return FLOOR+.1+(COVER-FLOOR-.1)*.5*(ease(f, 16, 44)+ease(f, 64, 94))

    contents(pan, level)
    # Two measures of 325 ml. Each jug leaves before the second enters.
    for start, end in ((11, 39), (59, 89)):
        jug = jug_pour((3.1, 0, 20.25), level, start=start, end=end, flight=5,
                       contact=38.03, offset=9, approach=start-10)
        move = group('Exchange jug')
        jug.parent = move
        if start > 11:
            key(move, start-16, (26, -16, 0))
            key(move, start-5, (0, 0, 0))
        else:
            key(move, end+4, (0, 0, 0))
            key(move, end+12, (34, 18, 0))
    camera((3.8, 1, 8.6), 60, 48 if view == 'main' else 58, 6)


def boil(view):
    pan = dutch_oven()
    skillet_hob(pan, Heat.TO_LOW)
    top = contents(pan, lambda f: COVER, cooking=True)
    _vapour(top)
    ring = group('Boiling perimeter', parent=top)
    ring.scale = (1.57, 1.57, 1.24)
    rolling_boil(ring, 1, 40, color='#d8915d')
    simmer(top, True)
    camera((4.3, 0, 4), 56, 49 if view == 'main' else 57)


def reduce(view):
    pan = dutch_oven()
    skillet_hob(pan, Heat.LOW)
    top = contents(pan, lambda f: COVER-.66*ease(f, 67, 103), cooking=True)
    _vapour(top, start=59)
    simmer(top, True)
    cover = lid(pan)
    for f in FRAMES:
        close = ease(f, 1, 34)
        release = ease(f, 55, 80)
        carry = ease(f, 68, 96)
        key(cover, f, (8*(1-close)+53*carry, 5*(1-close), SEAT+9*(1-close+release)),
            (-.46*(1-close), .57*carry, 0))
    camera((0, 1, 9.5), 64, 42 if view == 'main' else 54, 5)


def bake(view):
    _, door = oven()
    pan = dutch_oven()
    contents(pan, lambda f: COVER, cooking=True)
    cover = lid(pan)
    cam = camera((0, -24, 21), 65)
    for f in FRAMES:
        closing = ease(f, 2, 24)
        wide = ease(f, 22, 43)
        load = ease(f, 43, 74)
        seal = ease(f, 75, 99)
        key(door, f, rot=(pi/2*(1-seal), 0, 0))
        key(pan, f, (0, -24+42.15*load, RACK+1.5*(1-load)))
        key(cover, f, (-5*(1-closing), 4.5*(1-closing), SEAT+10*(1-closing)))
        elevation = (48 if view == 'main' else 55)*(1-wide)+10*wide
        frame_camera(cam, f, (0, -24*(1-wide), 24-2*wide), 78+28*wide, elevation, 9+2*wide)
