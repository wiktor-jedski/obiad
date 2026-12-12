"""Reserve pot: toast the garlic, add the rice and absorb two measures of water."""

from math import cos, pi, sin
from random import Random

from assets.appliances.hob import Heat, hob
from assets.cookware.glass_lid import SEAT, glass_lid
from assets.cookware.pot import POT_FLOOR, pot
from assets.ingredients.dice import minced_garlic
from assets.ingredients.rice import WHITE, rice_surface
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import ball, cyl, group
from core.timing import FRAMES
from effects.frying import sizzle
from effects.steam import steam
from operations.boil import water_surface
from operations.cover import jug_pour
from operations.oil import SURFACE, oil
from operations.seasoning import shake
from operations.slide import pour_grains, slide, tip_board

GOLDEN = '#cf8134'
DRY = 1.67
WET = DRY+470/(pi*8.96**2)


def _garlic(pan, *, fry=False):
    oil(pan)
    poses = tip_board(pan, 21, 65) if fry else None
    if fry:
        sizzle(pan, 31, 108, SURFACE)
    browning = tint('#ffe4a6', [(35, '#ffe4a6'), (71, '#f4c572'), (104, GOLDEN)]) if fry else mat(GOLDEN)
    for i in range(20):
        y = (i%5-2)*1.71
        x = (i//5-1.5)*2.67
        piece = minced_garlic(pan)
        piece['body'], piece['inside'] = piece.name, pan['wall']
        piece.data.materials[0] = browning
        end = (x+.52*cos(5*i), y+.43*sin(i), POT_FLOOR+.325)
        yaw = i*.77
        if poses is not None:
            slide(piece, poses, 23+12*(i//5)+i%5, 1.07+1.98*(i//5), y, .33, 0, end, yaw)
        else:
            piece.location = end
            piece.rotation_euler.z = yaw


def fry_garlic(view):
    pan = pot(-5.1)
    hob(pan, Heat.MEDIUM)
    _garlic(pan, fry=True)
    camera((-.54, 0, 7.41), 46, 54 if view == 'main' else 68)


def _rice(pan, *, covered):
    # The loose grains keep their size. The packed bed grows as the scoop empties,
    # and later as the grains take up the cooking water.
    bed = group('Rice bed', parent=pan)
    bed['role'] = 'soft'
    rice_surface(bed, 8.31, 926, lambda r: .046*cos(3*r))
    base = cyl('Packed rice', (0, 0, 0), 8.64, 1, WHITE, .1, bed, n=96)
    for f in FRAMES:
        amount = 1 if covered else ease(f, 21, 45)
        depth = DRY-POT_FLOOR+1.49*ease(f, 32, 96) if covered else (DRY-POT_FLOOR)*amount
        key(bed, f, (0, 0, POT_FLOOR+depth))
        scale_at(bed, f, (amount**.5, amount**.5, 1))
        scale_at(base, f, (1, 1, depth))
        key(base, f, (0, 0, -depth/2))


def _add_grains(pan):
    rng = Random(53)
    grains, occupied = [], []
    for i in range(77):
        x, y = (i%11-5)*1.05, (i//11-3)*1.39
        pos = x+rng.uniform(-.13, .13), y+rng.uniform(-.18, .18), DRY+.1
        occupied.append((*pos[:2], .32))
        grain = ball('Dry rice', pos, (.309, .14, .106), WHITE, pan)
        grain['body'], grain['inside'] = grain.name, pan['wall']
        grains.append(grain)
    pour_grains(pan, grains)
    return occupied


def season_rice(view):
    pan = pot(-5)
    hob(pan, Heat.MEDIUM)
    _garlic(pan)
    _rice(pan, covered=False)
    occupied = _add_grains(pan)
    shake(pan, occupied, pepper=False, level=DRY+.15, first=48, duration=10)

    def level(f):
        return POT_FLOOR+.03+(DRY-POT_FLOOR-.03)*ease(f, 73, 76)+(WET-DRY)*ease(f, 74, 95)

    top = water_surface(pan, level, start=89, stop=103)
    for f in range(66, 77):
        fill = ease(f, 69, 76)
        scale_at(top, f, (fill,)*3)
    jug_pour((-1.28, -2.61, 17.4), level, approach=55, start=69, end=90, contact=4, offset=46)
    camera((-.9, 0, 7.23), 48, 49 if view == 'main' else 61)


def cover_rice(view):
    pan = pot(0)
    hob(pan, Heat.TO_LOW)
    _rice(pan, covered=True)
    top = water_surface(pan, lambda f: WET-1.23*ease(f, 32, 94), start=0, stop=43, covered=True)
    lid = glass_lid()
    plume = steam(lid, -4.21, 3.1, 2.03, 5.94, .46)
    for f in FRAMES:
        place = ease(f, 3, 37)
        key(lid, f, (-7.81*(1-place), 0, SEAT+8.41*(1-place)), (0, .35*(1-place), 0))
        scale_at(plume, f, (place*(1-.83*ease(f, 81, 105)),)*3)
        scale_at(top, f, (1-ease(f, 44, 75),)*3)
    camera((2.3, -.31, 6.09), 46, 56 if view == 'main' else 72)
