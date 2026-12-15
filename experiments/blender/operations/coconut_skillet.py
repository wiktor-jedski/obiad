"""Complete a sautéed vegetable curry with chickpeas, coconut milk, stock and paste."""

from functools import partial
from math import atan, pi, sin, tau
from random import Random

import bpy
from mathutils import Vector

from assets.appliances.hob import Heat
from assets.containers.tin import SMALL_INSIDE, tin
from assets.ingredients.chickpea import BEANS, HEIGHT, chickpea
from assets.ingredients.pastes import spoonful
from assets.ingredients.seasoning import peppercorn, salt_crystal
from assets.utensils.shaker import shaker
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.geometry import Surface
from core.materials import finish, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group
from effects.boil import rolling_boil
from effects.frying import pan_steam
from effects.liquids import horizontal_cut
from effects.simmer import swirl
from operations.cover import jug_pour
from operations.pour import flow, tip
from operations.prep_sequence import sequence
from operations.saute_slices import sauce
from operations.seasoning import _emit, _rock_jar
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep
from operations.tip_skillet import transfer
from operations.vegetable_skillets import (
    _seat,
    mushrooms,
    onions,
    scallions,
    station,
    zucchini,
)

MILK = '#fff6db'
BROTH = '#e8a53b'
CREAM = '#f8dfac'
PASTE = '#ad2616'
CURRY = '#e6863f'
LEVEL = 2.37


def _spots():
    rng = Random(783)
    cells = []
    while len(cells) < BEANS:
        x, y = rng.uniform(-13.27, 13.27), rng.uniform(-13.27, 13.27)
        if x*x+y*y > 13.43**2 or (-2.47 < x < 1.59 and abs(y+5.39) < 2.78):
            continue
        if all((px-x)**2+(py-y)**2 > 1.71**2 for px, py in cells):
            cells.append((x, y))
    cells.sort()
    for i in range(0, BEANS, 8):
        cells[i:i+8] = sorted(cells[i:i+8], key=lambda xy: xy[1])
    return cells


def _pulses(layer, bed, adding):
    pulses = []
    for i, (x, y) in enumerate(_spots()):
        obj = chickpea(i, layer)
        obj['body'] = obj.name
        obj.location = (x, y, 0)
        obj.rotation_euler.z = sin(i*4.62)*pi
        pulses.append(obj)
    _seat(pulses, bed)
    if adding:
        poses = feed_board(None, 18, 81, travel=16.48, height=14.32)
        for i, obj in enumerate(pulses):
            c, r = divmod(i, 8)
            row = r-3.5 if c < 10 else r-1.5
            release = 18+6*c+3*(r%2)
            end = obj.location.copy()
            slide(obj, poses, release, .71+1.32*c, row*1.3, HEIGHT/2+.018, 0,
                  end, obj.rotation_euler.z, .63)
            # Drop vertically through the last gap in the layer. The landing
            # height includes neighbouring caps, rings and half-moons.
            for dt in (8, 9):
                z = end.z+(14.32-end.z)*(1-(dt/10)**2)
                key(obj, release+dt, (end.x, end.y, z), (0, 0, obj.rotation_euler.z))


def _base(view, *, adding=False, heat=Heat.MEDIUM):
    pan = station(heat=heat)
    layer = group('Vegetable curry')
    layer['inside'] = pan['wall']
    bed = []
    onions(layer, bed)
    mushrooms(layer, bed)
    zucchini(layer, bed, combined=True)
    scallions(layer, bed, combined=True)
    _pulses(layer, bed, adding)
    camera((2.3, 4.3, 3.64), 68, 43 if view == 'main' else 54, 13)
    return pan, layer, bed


def add_batches(view):
    sequence(view, (57, partial(transfer, ingredient=scallions)), (105, partial(_base, adding=True)))


def _level(f):
    return .57+.98*ease(f, 20, 42)+(LEVEL-1.55)*ease(f, 68, 94)


def milk_and_broth(view):
    pan, _, _ = _base(view)
    can = tin('#78a6a4', small=True)
    r, h = SMALL_INSIDE[-1]
    plane = horizontal_cut('Coconut milk', [(0, .22), *SMALL_INSIDE, (0, h)], MILK, can)
    lip = (-4.2, -2.6, 14.5)
    contact = atan((h-.22-200/(pi*r*r))/r)
    angles = tip(can, plane, SMALL_INSIDE, lip, contact, 15, 37, approach=1,
                 retreat=(38, 53), offset=-36)
    flow('Coconut stream', MILK, lip, 2.84, _level, 1.08, angles, 5, highlight='#fffeec')
    jug_pour((5.6, 1.21, 14.75), _level, start=63, end=89, color=BROTH, contact=54.6,
             approach=47, offset=37)
    shade = tint(CREAM, [(54, MILK), (95, CREAM)])
    sauce(pan, 'Coconut broth', shade, _level, spread=lambda f: ease(f, 18, 40)**.5)


def season_curry(view):
    pan, _, bed = _base(view)
    sauce(pan, 'Coconut broth', CREAM, lambda _: LEVEL)
    rng = Random(463)
    spots = []
    for pepper, first in ((False, 16), (True, 60)):
        offset = Vector((5.72, 3.48, 0))
        carrier = group('Shake over curry', offset)
        jar, holes = shaker(carrier, pepper=pepper)
        for f, extra in ((first-15, 22), (first-5, 0), (first+27, 0), (first+41, 22)):
            key(carrier, f, offset+Vector((extra, 0, 0)))
        poses = _rock_jar(jar, first, first+22, pepper)
        drops = []
        for i, f in enumerate(range(first, first+23, 2)):
            pos, rot = poses[f]
            start = offset+pos+rot @ (holes[2+i%2]+Vector((0, 0, .48)))
            while True:
                x = rng.uniform(-6.42, 1.24)+4.2*pepper
                y = rng.uniform(-4.4, 2.48)
                if all((a-x)**2+(b-y)**2 > .61**2 for a, b in spots):
                    break
            spots.append((x, y))
            grain = peppercorn(pan, (x, y, 0)) if pepper else salt_crystal(pan, (x, y, 0), i)
            drops.append((grain, f, start))
        graph = bpy.context.evaluated_depsgraph_get()
        for grain, f, start in drops:
            dz = Surface.evaluated(grain, graph).drop(LEVEL-.23, bed)
            end = grain.location.copy()
            end.z += dz
            _emit(grain, f)
            grain['inside'] = pan['wall']
            for dt in range(12):
                point = start.lerp(end, min(1., dt/8))
                t = dt/11
                point.x -= 2.8*t*(1-t)
                point.y -= 2.2*t*(1-t)
                point.z = start.z+(end.z-start.z)*(.74*t+.26*t*t)
                key(grain, f+dt, point)
            if not pepper:
                scale_at(grain, f+12, (1,)*3)
                scale_at(grain, f+20, (0,)*3)


def _boil(surface, start, color):
    # Keep the active ring out in the clear broth, away from the raised
    # layer of vegetables. The expanding ripples still fit within 15.5 cm.
    surface.scale = (1.72, 1.72, 1.43)
    rolling_boil(surface, start, 105, color=color)


def bring_to_boil(view):
    pan, layer, _ = _base(view, heat=Heat.TO_HIGH)
    surface = sauce(pan, 'Coconut broth', CREAM, lambda _: LEVEL)
    stir_layer(layer, 19, 92, tau)
    sweep(pan, 19, 92, tau, depth=1.38)
    _boil(surface, 49, '#dfa64e')
    pan_steam(pan, warming=True)


def _teaspoon(layer):
    spoon = tasting_spoon()
    paste = spoonful('Red curry paste', PASTE)
    # Seat a scant teaspoon in the small round well, not a heaped tablespoon.
    paste.scale = (.42, .63, .55)
    for f in range(1, 45):
        reach, leave = ease(f, 1, 14), ease(f, 29, 44)
        angle = 2.54*(ease(f, 16, 24)-ease(f, 29, 40))
        pos = Vector((11*(1-reach)+47*leave, -3.72, 10.77))
        key(spoon, f, pos, (angle, 0, 0))
        if f <= 23:
            slip = ease(f, 20, 23)
            start = pos+spoon.rotation_euler.to_matrix() @ Vector((0, -.54*slip, .86*slip))
            key(paste, f, start, (angle, 0, 0))
    paste.parent = layer
    for f in range(24, 33):
        t = (f-23)/9
        p = start.lerp(Vector((0, -5.39, LEVEL+.14)), t)
        p.z = start.z+(LEVEL+.14-start.z)*t*t
        key(paste, f, p, (2.54+(pi-2.54)*t, 0, 0))
    for f in range(32, 77):
        t = ease(f, 33, 75)
        key(paste, f, (0, -5.39, LEVEL+.14-.31*t), (pi, 0, 1.14*t))
        scale_at(paste, f, (.42+1.24*t, .63-.32*t, .55*(1-t)))
    hidden_at(paste, 74, False)
    hidden_at(paste, 75, True)


def red_curry(view):
    pan, layer, _ = _base(view, heat=Heat.HIGH)
    _teaspoon(layer)
    surface = sauce(pan, 'Red coconut curry', tint(CURRY, [(42, CREAM), (95, CURRY)]), lambda _: LEVEL)
    ribbons = group('Paste wake', (0, -2.66, LEVEL), layer)
    ribbons.rotation_euler.z = pi/2
    for i in range(3):
        swirl(ribbons, i)
    for part in ribbons.children:
        part.active_material = finish('Blooming spice', '#df5623', .26)
    stir_layer(layer, 44, 94, tau)
    sweep(pan, 44, 94, tau, depth=1.38)
    _boil(surface, 1, '#ffba66')
    pan_steam(pan, warming=False)
