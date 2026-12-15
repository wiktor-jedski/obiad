"""Enrich the meat stock, simmer under an offset lid, taste and adjust."""

from math import cos, pi, sin

import bpy

from assets.appliances.hob import Heat
from assets.cookware.board import board
from assets.ingredients.allspice import berry
from assets.ingredients.bouquet import PARSLEY, bulb_half, leek, root_cut, sprig
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.peels import CARROT, CELERIAC, COPPER, skin
from assets.ingredients.seasoning import peppercorn, salt_crystal
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.simmer import ripple, simmer
from operations.crostini import frame_camera
from operations.seasoning import _emit, shake
from operations.soup_kettle import AMBER, FULL, MEAT_TOP, PALE, lid_position, stock
from operations.spoon_work import taste

LEVEL = 5.91
AJAR = 3.24


def _vegetables():
    for side in (-1, 1):
        yield bulb_half(charred=True), -4.13, 3.51*side, 0, MEAT_TOP, 3.46
        yield root_cut(CELERIAC, int(side < 0)), -.67, 2.25*side, 0, MEAT_TOP, 4.5
        yield root_cut(PARSLEY, 1), -9.43, 2.5*side, pi if side > 0 else 0, 2.7, 1.47
        yield root_cut(PARSLEY, 0), 9.24, 2.5*side, pi if side > 0 else 0, 1.98, 1.81
        for i in range(2):
            yield root_cut(CARROT, i), -2.51+5.02*i, side*8.71, -pi/2, 1.53, 2.52
    yield leek(), 5.65, 0, 0, MEAT_TOP, 1.84


def _spices():
    for side in (-1, 1):
        yield bay_leaf(None), side*5.48, side*5.87, .21, LEVEL, 2.88
    for i in range(4):
        yield berry(None), (i-1.5)*1.6, -7, 0, LEVEL-.56, .48
    for i in range(10):
        yield peppercorn(None, (0, 0, 0)), (i%5-2)*1.23, -8.13-1.04*(i//5), 0, LEVEL-.07, .31
    for i in range(4):
        def flap(t, s):
            return 3.6*(t-.5), s*1.65*sin(.07+3*t), .21*s*s+.32*(2*t-1)**2
        paper, _ = skin('Onion paper', None, COPPER, flap, rows=12)
        yield paper, -6.31+i*4.14, 8.18, -.35, LEVEL-.14, 1.84


def _herbs():
    for i in range(4):
        x = (-6.22, -2.22, 1.79, 6.17)[i]
        yield sprig(lovage=i == 3), x, .03, 0, LEVEL-.09, 2.77


def grips(insert, opening):
    for mount in insert.children:
        if mount.name.startswith('Folding grip'):
            sign = 1 if mount.location.x < 0 else -1
            for f in FRAMES:
                key(mount, f, rot=(0, sign*pi/2*(1-opening(f)), 0))


def _feed(items, first, last, *, queued=False, stacked_on=None):
    # The board is drawn back below its load. The low edge clears each successive
    # column before the pieces leave the slope, preserving their lateral order.
    tray = board()
    tray.rotation_euler.z = pi/2
    lip = group('Aromatics lip')
    tray.parent = lip
    tray.location.x = 13
    def pose(f):
        reach = ease(f, first-12, first)
        travel = min(1, max(0, (f-first)/(last-first)))
        leave = ease(f, last, last+8)
        approach = (102 if queued else 56)*(1-reach)
        return -10.86+23*travel+approach+56*leave, .205*reach
    for f in FRAMES:
        x, angle = pose(f)
        key(lip, f, (x, -58*ease(f, last, last+8) if not queued else 0, 12.7), (0, -angle, 0))
    for obj, x, y, yaw, z, half in items:
        obj.rotation_mode = 'ZYX'
        release = min(last, first+round((x+half+10.7)*(last-first)/23))
        rest = .23 if obj.name.startswith('Peppercorn') else .09 if obj.name.startswith('Bay leaf') else 0
        rest += .096
        if stacked_on is not None:
            rest += z-stacked_on
        for f in range(1, release+1):
            px, angle = pose(f)
            offset = x+11.95-24*(f-first)/(last-first) if f > first else x+11.95
            sx = px+offset*cos(angle)-rest*sin(angle)
            sz = 12.7+offset*sin(angle)+rest*cos(angle)
            key(obj, f, (sx, y, sz), (0, -angle, yaw))
        for dt in range(1, 10):
            t = dt/9
            key(obj, release+dt, (sx+(x-sx)*t, y, sz+(z-sz)*t*t), (0, -angle*(1-t), yaw))


def aromatics(pot, *, herbs=False, adding=None):
    collections = [_vegetables(), _spices()]
    if herbs:
        collections.append(_herbs())
    for i, batch in enumerate(collections):
        items = list(batch)
        for obj, x, y, a, z, half in items:
            obj['inside'] = pot['wall']
            obj.location = (x, y, z)
            obj.rotation_euler.z = a
        if adding == 'roots' and i < 2:
            _feed(items, 29+42*i, 50+42*i, queued=bool(i))
        if adding == 'herbs' and i == 2:
            _feed(items, 31, 64)


def roots(view):
    def level(f):
        return FULL+(LEVEL-FULL)*ease(f, 35, 62)
    pot, insert, _, surface = stock(Heat.LOW, level, PALE, covered=lambda f: 1-ease(f, 1, 21))
    lid_position(lambda f: (0, ease(f, 1, 11), ease(f, 5, 23)))
    grips(insert, lambda f: ease(f, 12, 24))
    aromatics(pot, adding='roots')
    for i in range(5):
        ripple(surface, ((i-2)*3.93, 2.52*cos(i)), 40+4*i, 2.19)
    simmer(surface, True)
    cam = camera((0, 0, 5), 56)
    for f in FRAMES:
        wide = ease(f, 10, 29)-ease(f, 90, 105)
        frame_camera(cam, f, (4*wide, 0, 1+6*wide), 49+24*wide, 51 if view == 'main' else 64)


def _level_salt(pot):
    spoon = tablespoon()
    salt = ball('Level salt', (0, 0, -.38), (2.54, 1.56, .56), '#fffffa', spoon)
    salt['role'] = 'soft'
    for f in FRAMES:
        tilt = 2.05*(ease(f, 44, 58)-ease(f, 60, 71))
        away = 1-ease(f, 33, 45)+ease(f, 58, 72)
        key(spoon, f, (44*away, -2, 14.8), (tilt, 0, 0))
        fall = ease(f, 47, 57)
        key(salt, f, (0, -1.35*fall, -.38+.66*fall))
        scale_at(salt, f, (1-fall,)*3)
    for i in range(24):
        f0 = 47+2*(i//4)
        a = 2.05*ease(f0, 44, 58)
        grain = salt_crystal(pot, (0, 0, 0), i)
        _emit(grain, f0, f0+16)
        grain['inside'] = pot['wall']
        for j in range(12):
            t = j/11
            x = (i%4-1.5)*.81*(1+.69*t)+.64*((i//4)%2)*t
            y = -2-2.46*cos(a)-1.04*t
            z = LEVEL+(14.8-2.46*sin(a)-LEVEL)*(1-.68*t-.32*t*t)
            key(grain, f0+j, (x, y, z))
        scale_at(grain, f0+11, (1,)*3)
        scale_at(grain, f0+16, (0,)*3)


def infuse(view, *, herbs=False):
    def open_lid(f):
        return ease(f, 4, 17)-ease(f, 82, 99)
    pot, insert, _, surface = stock(Heat.LOW, LEVEL, AMBER, covered=lambda f: .74*(1-open_lid(f)))
    aromatics(pot, herbs=herbs, adding='herbs' if herbs else None)
    if herbs:
        grips(insert, lambda f: ease(f, 16, 26)-ease(f, 73, 84))
        lovage = bpy.context.scene.objects['Lovage']
        x, y, z = lovage.location
        key(lovage, 74, (x, y, z))
        key(lovage, 86, (x-.52, y, z-.38))
    else:
        _level_salt(pot)
    lid_position(lambda f: (AJAR*(1 if herbs else ease(f, 2, 10)), open_lid(f),
                            ease(f, 10, 28)-ease(f, 71, 89)))
    simmer(surface, True)
    camera((1.5, 0, 4.1), 68 if herbs else 56, 48 if view == 'main' else 61)


def adjust(view):
    pot, _, fluid, surface = stock(Heat.LOW, LEVEL, AMBER, covered=lambda f: 1-ease(f, 3, 18))
    lid_position(lambda f: (AJAR, ease(f, 1, 8), ease(f, 3, 18)))
    aromatics(pot, herbs=False)
    # The sprigs wilt against the far rim; leave a clear lane for the tasting spoon.
    for i in range(4):
        herb = sprig(lovage=i == 3)
        herb.location = (-6+4*i, 4.9, LEVEL-.62)
    taste(fluid, lambda _: LEVEL, AMBER, start=6)
    tool = bpy.context.scene.objects['Tasting spoon']
    reach = group('Taste off the near edge')
    tool.parent = reach
    for f in FRAMES:
        key(reach, f, (-4, -1.2-47*(1-ease(f, 6, 21)+ease(f, 46, 61)), 4.6*(1-ease(f, 18, 24))))
    ripple(surface, (-3.6, -1.1), 27, 2.35)
    occupied = [(x, y, .94) for x in range(-7, 8) for y in range(2, 8)]
    for first, pepper in ((62, False), (86, True)):
        shake(pot, occupied, pepper=pepper, first=first, duration=12, level=LEVEL)
    for grain in pot.children:
        if grain.get('role') == 'particle':
            grain.delta_scale *= .49  # fine shaker salt and cracked pepper
    camera((3, 0, 4.1), 55, 53 if view == 'main' else 67)
