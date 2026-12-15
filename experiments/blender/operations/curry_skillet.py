"""Keep the same pan, cuts and stir trajectories from chicken through the last sauté."""

from math import cos, sin, sqrt
from random import Random

import bpy
from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.batter_bowl import batter_bowl
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.curry_chicken import BROWNED, COATED, coat, cube
from assets.ingredients.curry_vegetables import linked, peas, peppers
from assets.ingredients.dice import onion_dice
from assets.ingredients.root_shreds import shreds
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from core.primitives import ball, group
from effects.frying import pan_steam, sizzle
from operations.chicken_bowl import MEAT, ONION, bowl_site
from operations.preheat import heat_skillet, skillet_hob
from operations.skillet_spill import spill
from operations.slide import slide
from operations.stir_fry import feed_board, sweep

PEPPERS = 28
CARROT = 36
PEAS = 48
VEG = PEPPERS+CARROT


def _spots(count, radius):
    rng = Random(3400+count)
    points = []
    spacing = 1.37*radius/sqrt(count)
    for _ in range(5000):
        a = rng.uniform(0, 6.283)
        r = radius*sqrt(rng.random())
        p = Vector((r*cos(a), r*sin(a), FLOOR))
        if all((q-p).length >= spacing for q in points):
            points.append(p)
            if len(points) == count:
                return points
    raise ValueError('Insufficient pan area for sauté')


def _stir(pos, t):
    r = pos.xy.length
    a = (4.72-.116*r)*t
    x, y = pos.xy
    return Vector((x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), pos.z)), a


def _cook(pan, pieces, spots, start, *, cooking):
    if cooking:
        sweep(pan, start, 96, 4.52)
        paddle = next(o for o in pan.children if o.name.startswith('Wooden turner'))
        key(paddle, start-20, (0, 40, 43))
        sizzle(pan, 22, 105, FLOOR+.13)
    for i, (piece, pos) in enumerate(zip(pieces, spots, strict=True)):
        for f in range(start, 102, 2) if cooking else (101,):
            u = ease(f, start, 98)
            point, a = _stir(pos, u)
            yaw = .57*sin(i*1.72)+a+.38*sin(i*3.47)*u
            if cooking:
                key(piece, f, point, (0, 0, yaw))
            else:
                piece.location = point
                piece.rotation_euler.z = yaw


def _station(view):
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    hot_oil(pan)
    pan_steam(pan, warming=False)
    camera((3, 5, 6), 69, 46 if view == 'main' else 54, 25)
    return pan


def _batch(name, pan):
    batch = group(name, parent=pan)
    batch['role'] = 'soft'
    return batch


def _pour_bowl(pieces, spots):
    bowl = batter_bowl()
    order = sorted(range(len(pieces)), key=lambda i: pieces[i].location.x)
    destinations = sorted(spots, key=lambda p: p.x)
    for i, p in zip(order, destinations, strict=True):
        p.z = FLOOR+(.56 if pieces[i].name.startswith('Onion dice') else 0)
        spots[i] = p
    spill(bowl, pieces, spots, (22, 0, 8), (3.4, 0, 10.1), 17, 47)


def chicken(pan=None, *, fry=False):
    parts = _batch('Chicken in curry', pan)
    colors = coat(COATED, BROWNED, 45, 98) if fry else BROWNED
    onion = tint('#d79643', [(44, '#ffe2a6'), (96, '#d79643')]) if fry else '#d79643'
    pieces = []
    for i in range(MEAT+ONION):
        piece = cube(parts, i, colors) if i < MEAT else onion_dice(parts, pulp=onion, peel='#ba7631')
        x, y, z = bowl_site(i)
        if i >= MEAT:
            z += .47-(1.96 if i%2 else .21)
            x, y = -x, -y
        elif i >= 30 and i%2:
            z += .75
        piece.location = (x*cos(4.6)-y*sin(4.6), x*sin(4.6)+y*cos(4.6), z)
        piece.rotation_euler.z = .39*sin(i*1.72)
        pieces.append(piece)
    spots = _spots(len(pieces), 13.23)
    if fry:
        _pour_bowl(pieces, spots)
    else:
        indices = sorted(range(len(pieces)), key=lambda i: pieces[i].location.x)
        for i, pos in zip(indices, sorted(spots, key=lambda p: p.x), strict=True):
            spots[i] = pos
            pos.z += .56 if i >= MEAT else 0
    _cook(pan, pieces, spots, 57, cooking=fry)
    return pieces


def fry_chicken(view):
    chicken(_station(view), fry=True)


def fond(pan):
    marks = _batch('Baked-on curry traces', pan)
    for i in range(24):
        r = 9+4.3*sin(7*i)
        ball('Browned traces', (r*cos(i), r*sin(i), FLOOR+.012), (.52, .22, .024),
             '#73381d', marks, (0, 0, 2.4*i))


def more_oil(view):
    heat_skillet(view, heat=Heat.MEDIUM)
    fond(bpy.data.objects['Frying pan'])


def _parcels(template, count, parent):
    template.parent = parent
    return [template]+[linked(template, parent) for _ in range(count-1)]


def vegetables(pan=None, *, fry=False, frozen=False):
    cuts = _batch('Softening vegetables', pan)
    pieces = _parcels(peppers(fry=fry), PEPPERS, cuts)
    pieces.extend(shreds(cuts, seed=i) for i in range(CARROT))
    positions = _spots(VEG, 13.14)
    if fry:
        board = feed_board(pan, 12, 42, travel=11.4)
        order = sorted(range(VEG), key=lambda i: positions[i].x)
        for n, i in enumerate(order):
            row, col = divmod(n, 5)
            dx, dy = 1.55+(row//2)*1.91, (col-2)*2.02
            slide(pieces[i], board, 12+row*2+col%2, dx, dy, .43*(row%2), 0,
                  positions[i], .57*sin(i*1.72), 1.43)
    _cook(pan, pieces, positions, 53, cooking=fry)
    if fry:
        return pieces
    green = _parcels(peas(thaw=frozen), PEAS, cuts)
    for i, piece in enumerate(green):
        layer, slot = divmod(i, 16)
        a, r = slot*2.4+.3*layer, 5.85*sqrt((slot+.5)/16)
        piece.location = (r*cos(a), r*sin(a), .58+layer*1.38)
    pea_sites = _spots(PEAS, 12.59)
    if frozen:
        _pour_bowl(green, pea_sites)
    else:
        order = sorted(range(PEAS), key=lambda i: green[i].location.x)
        for i, p in zip(order, sorted(pea_sites, key=lambda p: p.x), strict=True):
            pea_sites[i] = p
    positions = [part.location.copy() for part in pieces]
    pieces.extend(green)
    _cook(pan, pieces, positions+pea_sites, 58, cooking=frozen)
    return pieces


def fry_vegetables(view, *, frozen=False):
    pan = _station(view)
    fond(pan)
    vegetables(pan, fry=not frozen, frozen=frozen)
