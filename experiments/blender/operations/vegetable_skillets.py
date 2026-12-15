"""Two skillet stations: sweat diced aromatics, brown mushrooms and fry separate batches."""

from functools import partial
from math import cos, pi, sin, tau
from random import Random

import bpy
from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.dice import minced_garlic, onion_dice
from assets.ingredients.minced_scallion import COLORS, ring
from assets.ingredients.mushroom import FLESH, SKIN
from assets.ingredients.vegetable_moons import PITCH, split_mushroom, zucchini_moon
from core.camera import camera
from core.materials import finish, tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import group
from effects.frying import pan_steam, sizzle
from effects.rigid_food import _shape
from effects.steam import steam
from operations.preheat import heat_skillet, skillet_hob
from operations.prep_sequence import sequence
from operations.saute_slices import ONION, sauce
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep

# Leave room for the turner's working edge at the start of the sweep.
CELLS = [(c, r) for c in range(4) for r in range(5) if not (c in (1, 2) and r == 1)]
MUSHROOMS = [(c, r) for c, r in CELLS if (c+r)%3 != 1]
FRIED = '#e6b353'


def station(*, second=False, heat=Heat.MEDIUM, oil=True):
    pan = skillet()
    if second:
        _copper(pan)
    if heat:
        skillet_hob(pan, heat)
    if oil:
        film, glints = hot_oil(pan)
        if second:
            for item in (film, *glints):
                item.scale.x = item.scale.y = .5**.5
    return pan


def _copper(pan):
    grip = next(o for o in pan.children if o.name.startswith('Skillet grip'))
    grip.active_material = finish('Copper grip', '#c46031', .31)
    pan.rotation_euler.z = .56


def _heat(view, second):
    heat_skillet(view, dose=.5 if second else 1.)
    if second:
        _copper(bpy.data.objects['Frying pan'])


def _cell(column, row):
    return (column-1.5)*5.56, (row-2)*4.37


def _spots(rows, cols, dx, dy):
    rng = Random(865)
    for i in range(cols*rows):
        c, r = divmod(i, rows)
        x = (c-(cols-1)/2)*dx+rng.uniform(-.27, .27)
        y = (r-(rows-1)/2)*dy+rng.uniform(-.38, .38)
        if abs(x) > 2.45 or abs(y+5.4) > 3.04:
            yield c, r, x, y


def _seat(items, bed):
    """Use the already placed layers, including the dice, as the next supports."""
    graph = bpy.context.evaluated_depsgraph_get()
    for obj in items:
        depth = _shape(obj, graph).drop(FLOOR, bed)
        obj.location.z += depth


def onions(parent, bed, *, adding=False):
    flesh = translucent('Sweet onion', ONION, .73)
    if adding:
        poses = feed_board(None, 11, 45, travel=13.8)
        flesh = tint(ONION, [(44, '#fff8db'), (96, ONION)])
        alpha = flesh.node_tree.nodes['Principled BSDF'].inputs['Alpha']
        for f, value in ((45, 1), (96, .73)):
            alpha.default_value = value
            alpha.keyframe_insert('default_value', frame=f)
    pieces = []
    for c, r, x, y in _spots(6, 8, 2.92, 3.48):
        if x*x+y*y > 13.1**2:
            continue
        obj = onion_dice(parent, pulp=flesh, peel='#dca751')
        obj.location = (x, y, FLOOR+.56)
        obj.rotation_euler.z = .89*sin(c+3*r)
        if adding:
            slide(obj, poses, 11+4*c+r%3, .92+1.79*c, (r-2.5)*1.79, .56, 0,
                  obj.location.copy(), obj.rotation_euler.z)
        pieces.append(obj)
    if not adding:
        _seat(pieces, bed)


def _cap(parent, i, flesh, skin):
    root, _ = split_mushroom(1+i%4, 1, parent, skin=skin, flesh=flesh)
    root['body'] = root.name
    for part in root.children:
        part.rotation_euler = (-pi/2, 0, pi/2)
        part.location = (2.43, -1.29, 0)
    return root


def mushrooms(parent, bed, *, adding=False):
    flesh, skin = FLESH, SKIN
    if adding:
        poses = feed_board(None, 11, 44, travel=14.1)
        flesh = tint(FLESH, [(51, '#fff0d6'), (100, FLESH)])
        skin = tint(SKIN, [(51, '#ad6035'), (100, SKIN)])
    items = []
    for i, (c, r) in enumerate(MUSHROOMS):
        x, y = _cell(c, r)
        obj = _cap(parent, i, flesh, skin)
        obj.location = (x+.27*sin(i), y+.43, 0)
        obj.rotation_euler.z = .39*cos(i*2.7)
        items.append(obj)
    for i in range(7):
        obj = minced_garlic(parent)
        obj['body'] = obj.name
        obj.location = (-9.5+3.16*i, 1.77+.49*sin(2*i), 0)
        obj.rotation_euler.z = 1.3*sin(2*i)
        items.append(obj)
    _seat(items, bed)
    if adding:
        # Feed the near half of the pan from the near lane; cut trajectories
        # never have to exchange sides in the air.
        for obj, col, row in _lanes(items[:len(MUSHROOMS)]):
            _unroll(obj, poses, 13+5*col-3*row, .73+1.32*col, row*5.61-2.82, 1.35, 1.1)
        for j, obj in enumerate(items[len(MUSHROOMS):]):
            slide(obj, poses, 42+j//3, 10.86, (j-3)*1.35, .35, 0,
                  obj.location.copy(), obj.rotation_euler.z)


def _lanes(items):
    rows = sorted(items, key=lambda obj: obj.location.y)
    split = (len(rows)+1)//2
    for r, lane in enumerate((rows[:split], rows[split:])):
        for c, obj in enumerate(sorted(lane, key=lambda obj: obj.location.x)):
            yield obj, c, r


def _unroll(obj, poses, release, x, y, height, thickness, *, roll_at=.27):
    """Ride the board flat on the longitudinal seam, roll forward on release."""
    end, yaw = obj.location.copy(), obj.rotation_euler.z
    for f in range(1, release+1):
        lip, tilt = poses[f]
        u = min(x, .41*(release-f)-thickness*.64)
        pos = lip+Vector((u*cos(tilt)-height*sin(tilt), y, u*sin(tilt)+height*cos(tilt)))
        key(obj, f, pos, (pi/2-tilt, 0, pi/2))
    for dt in range(1, 11):
        t = dt/10
        p = pos.lerp(end, t)
        p.z = pos.z+(end.z-pos.z)*t*t
        p.x -= max(0, end.x-pos.x+4.4)*t*(1-t)
        turn = ease(t, roll_at, .98)
        key(obj, release+dt, p, ((pi/2-tilt)*(1-turn), 0, pi/2+(yaw-pi/2)*turn))


def zucchini(parent, bed, *, adding=False, combined=False):
    flesh, skin = FRIED, '#42662a'
    if adding:
        poses = feed_board(None, 10, 47, travel=14.3)
        flesh = tint(FRIED, [(48, '#ecf3b2'), (77, '#e8d880'), (101, FRIED)])
        skin = tint(skin, [(53, '#295832'), (99, skin)])
    items = []
    for i, (c, r) in enumerate(CELLS):
        x, y = _cell(c, r)
        obj = group('Courgette slice', parent=parent)
        obj['body'] = obj.name
        piece = zucchini_moon(i%12, obj, flesh=flesh, skin=skin)
        piece.rotation_euler.x = -pi/2
        piece.location.y = -1.19
        obj.location = (x+.23*cos(i*1.6), y-.72*combined+.26*sin(2*i), 0)
        obj.rotation_euler.z = .35*sin(2.42*i)+pi*(i%2)
        items.append(obj)
    _seat(items, bed)
    if adding:
        for obj, c, r in _lanes(items):
            # The shallow wall rises 0.03 cm over the outside centimetre of
            # the flat base. Rest the slices on the film at that level.
            obj.location.z += .03
            _unroll(obj, poses, 12+4*c+2*r, .84+1.56*c, (r-.5)*5.56, 1.28, PITCH,
                    roll_at=.46)
    return items


def scallions(parent, bed, *, adding=False, combined=False):
    if adding:
        poses = feed_board(None, 11, 44, travel=13.9)
    items = []
    spots = [(c, r, x, y) for c, r, x, y in _spots(6, 8, 2.96, 3.55) if x*x+y*y < 13.4**2]
    for i, (c, r, x, y) in enumerate(spots):
        lane = (c+3*r)%4
        obj, _ = ring(lane, parent)
        obj['body'] = obj.name
        obj.location = (x+.69*combined, y+.28*cos(i), 0)
        obj.rotation_euler.z = sin(i)
        cooked = ('#ead582', '#a7bc46', '#7da221', '#37732f')[lane]
        if adding:
            obj.data.materials[0] = tint(cooked, [(46, COLORS[lane]), (92, cooked)])
        else:
            obj.data.materials[0] = finish('Sweated scallion', cooked, .28)
        items.append(obj)
    _seat(items, bed)
    if adding:
        for obj, (c, r, _, _) in zip(items, spots):
            slide(obj, poses, 11+4*c+r%3, .89+1.72*c, (r-2.5)*1.68, .179, 0,
                  obj.location.copy(), obj.rotation_euler.z, .67)
    return items


def _cook(view, ingredient):
    second = ingredient in (zucchini, scallions)
    pan = station(second=second)
    camera((.9, 3.83, 3.65), 66, 42 if view == 'main' else 54, 18)
    layer = group('Frying vegetables')
    layer['inside'] = pan['wall']
    bed = []
    if ingredient == mushrooms:
        onions(layer, bed)
        sauce(pan, 'Mushroom juices', translucent('Released moisture', '#f8cc77', .63),
              lambda f: .54+.94*(ease(f, 24, 57)-ease(f, 59, 97)),
              spread=lambda f: ease(f, 21, 47)-ease(f, 79, 98))
        for x in (-7.36, -.94, 6.8):
            curl = steam(None, x, 1.2, 1.4, 9.84, x)
            scale_at(curl, 31, (0,)*3)
            scale_at(curl, 56, (1,)*3)
            scale_at(curl, 97, (.17,)*3)
    ingredient(layer, bed, adding=True)
    stir_layer(layer, 58, 96, tau)
    sweep(None, 58, 96, tau, depth=.67)
    sizzle(pan, 27, 105, .59)
    pan_steam(pan, warming=True)


def fry_batch(view, *, ingredient):
    if ingredient == mushrooms:
        _cook(view, ingredient)
    else:
        sequence(view, (32, partial(_heat, second=ingredient != onions)),
                 (105, partial(_cook, ingredient=ingredient)))
