"""Braise browned cubes in a shallow skillet, enrich and finish with peppers."""

from math import cos, sin, tau

from assets.appliances.hob import Heat
from assets.cookware.dipping_dish import FLOOR as BOWL_FLOOR
from assets.cookware.dipping_dish import dipping_dish
from assets.cookware.glass_lid import SKILLET_SEAT, skillet_lid
from assets.cookware.skillet import FLOOR, hot_oil
from assets.ingredients.herb_butter import compound
from assets.ingredients.roasted_pepper import ribbon
from core.materials import tint
from core.motion import ease, key, scale_at
from core.palette import SOUR_CREAM
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.liquids import liquid
from effects.simmer import simmer, swirl
from effects.steam import steam
from operations.cover import jug_pour
from operations.sear_cubes import meat, moons, station
from operations.seasoning import shake
from operations.slide import slide
from operations.spice_mix import add_spoonful, small_pour
from operations.stir_fry import feed_board, sweep

STOCK = '#b56425'
CREAM = '#ecad67'
GRAVY = '#df8448'
STOCK_Z = 1.13
CREAM_Z = 1.59
FIRST_TURN = 2.57


def _base(view, color, level, *, heat=Heat.MEDIUM, turn=0, wide=False, pouring=False):
    pan, layer = station(view, heat, wide=wide)
    meat(layer)
    moons(layer, level=.78 if pouring else level(1)-.04)
    layer.rotation_euler.z = turn
    if pouring:
        hot_oil(pan)
    broth = liquid(cyl('Pan sauce', (0, 0, 0), 15.36, 1, color, .09, pan, n=96))
    bub = group('Stew surface', parent=pan)
    simmer(group('Gentle simmer', (4.72, -6.31, 0), bub), gentle=heat == Heat.TO_LOW)
    for f in FRAMES:
        z = level(f)
        spread = ease(f, 20, 42)**.5 if pouring else 1
        key(broth, f, (0, 0, (z+FLOOR)/2))
        scale_at(broth, f, (spread, spread, z-FLOOR))
        key(bub, f, (0, 0, z))
        if pouring:
            scale_at(bub, f, (ease(f, 41, 58),)*3)
    return pan, layer


def braise(view):
    def level(f):
        return .57+(STOCK_Z-.57)*ease(f, 20, 50)
    _base(view, STOCK, level, heat=Heat.TO_LOW, turn=FIRST_TURN, wide=True, pouring=True)
    # The 4 cm radius jug starts with 250 ml at the first contact angle.
    jug = jug_pour((3.1, -3.2, 17.5), level, start=15, end=45, contact=49.15,
                   color='#e5a945', offset=24, width=.87)
    jug.parent = group('Withdraw empty jug')
    key(jug.parent, 49, (0, 0, 0))
    key(jug.parent, 66, (42, 0, 4))
    lid = skillet_lid()
    key(lid, 48, (-63, 2, 12))
    key(lid, 68, (-2, 0, 10))
    key(lid, 80, (0, 0, SKILLET_SEAT))
    trail = steam(lid, -8.23, 5.95, 1.98, 6, 1.16)
    scale_at(trail, 79, (0,)*3)
    scale_at(trail, 95, (1,)*3)


def _stir(pan, layer, start, end, angle=0):
    arc = tau-angle
    sweep(pan, start, end, arc, angle=angle, depth=1.86)
    tool = next(obj for obj in pan.children if obj.name == 'Wooden turner')
    # Keep the working edge above the frame before pickup and after withdrawal.
    path = group('Paddle clearance', parent=pan)
    tool.parent = path
    for f, h in ((start-16, 20), (start-8, 0), (end, 0), (end+13, 20)):
        key(path, f, (0, 0, h))
    for f in range(start, end+1):
        key(layer, f, rot=(0, 0, angle+arc*ease(f, start, end)))


def add_cream(view):
    def level(f):
        return STOCK_Z+(CREAM_Z-STOCK_Z)*ease(f, 24, 49)
    color = tint(STOCK, [(32, STOCK), (61, '#d78a3f'), (95, CREAM)])
    pan, layer = _base(view, color, level, heat=Heat.TO_MEDIUM, turn=FIRST_TURN, wide=True)
    small_pour('Cream', SOUR_CREAM, (-5.91, -1.5, 12.73), level, 19, 44, height=3.96)
    curls = group('Folding cream', parent=layer)
    curls.rotation_euler.z = -FIRST_TURN
    curls.scale = (1.81, 1.81, 1)
    for i in range(3):
        swirl(curls, i)
    for f in FRAMES:
        key(curls, f, (0, 0, level(f)))
    _stir(pan, layer, 59, 92, FIRST_TURN)


def season_stew(view):
    pan, _ = _base(view, CREAM, lambda f: CREAM_Z)
    # Keep the crystals and ground pepper in the exposed sauce channels.
    occupied = [(x, y, 2.16) for x in (-5, 0, 5) for y in (-6.6, 0, 6.6)]
    shake(pan, occupied, pepper=False, level=CREAM_Z, first=16, duration=11)
    shake(pan, occupied, pepper=True, level=CREAM_Z, first=48, duration=11)
    add_spoonful(pan, 'Sweet paprika', '#c73311', -2.55, -3.22, 86, CREAM_Z+.09, 130, powder=True)


def _chilled_butter(pan):
    dish = dipping_dish()
    pat = compound(pan, (0, 0, 0))
    for f in range(1, 49):
        t = ease(f, 2, 22)
        angle = 1.25*t-1.25*ease(f, 30, 48)
        x = -14+3.46*t-39*ease(f, 30, 48)
        z = 13+1.6*t
        key(dish, f, (x, 1, z), (0, angle, 0))
        if f <= 23:
            d = 8.66*ease(f, 10, 23)
            h = BOWL_FLOOR+2.28*ease(f, 16, 23)
            key(pat, f, (x+d*cos(angle)+h*sin(angle), 1, z-d*sin(angle)+h*cos(angle)), (0, angle, 0))
    key(pat, 31, (-3, 1, CREAM_Z-.21), (0, 0, 0))
    key(pat, 58, (-3.72, .6, CREAM_Z-.18), (0, 0, -.71))
    key(pat, 82, (-4.2, -3, CREAM_Z-.42), (0, 0, 1.9))
    scale_at(pat, 36, (1,)*3)
    scale_at(pat, 72, (1.26, .86, .52))
    scale_at(pat, 90, (0,)*3)


def fold_peppers(view):
    color = tint(CREAM, [(4, CREAM), (94, GRAVY)])
    pan, layer = _base(view, color, lambda f: CREAM_Z+.56*ease(f, 43, 82), wide=True)
    _chilled_butter(pan)
    poses = feed_board(pan, 39, 68, height=10.4, travel=13.7, approach=25)
    for frame, (edge, _) in poses.items():
        edge.x += 21*(1-ease(frame, 25, 38))
    for i in range(36):
        col, row = divmod(i, 3)
        strip = ribbon(i%6, layer)
        # The peeled walls flex on impact, then slip beneath the sauce in layers.
        strip['role'] = 'soft'
        start = 39+round(2.28*col)+row
        x = (col-5.5)*1.77
        y = (row-1)*(6.62+.51*sin(i))
        depth = 1.41+.36*cos(2.18*i)
        slide(strip, poses, start, 1+1.14*col, .43*(row-1), .91*(2-row), 0,
              (x, y, depth), .82*sin(1.63*i), .66)
        for p in strip.data.vertices:
            p.co.x += .29*sin(p.co.y*1.1+i)
    carrier = next(obj for obj in pan.children if obj.name == 'Maple board')
    exit_path = group('Clear the skillet', parent=pan)
    carrier.parent = exit_path
    for f, x in ((25, 21), (38, 0), (72, 0), (85, 15)):
        key(exit_path, f, (x, 0, 0))
    _stir(pan, layer, 79, 97)
