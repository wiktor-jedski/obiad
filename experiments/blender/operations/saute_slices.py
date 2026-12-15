"""Sweat sliced onions, drive off mushroom juices and deglaze the same skillet."""

from math import cos, sin
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.glass_lid import SKILLET_SEAT, skillet_lid
from assets.cookware.skillet import FLOOR
from assets.ingredients.mushroom import FLESH, SKIN, slice_mushroom
from assets.ingredients.onion_strip import onion_strip
from core.camera import camera
from core.materials import finish, tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.liquids import liquid
from effects.simmer import simmer
from effects.steam import steam
from operations.butter import butter_film
from operations.clarified_butter import fry_pan
from operations.cover import jug_pour
from operations.seasoning import shake
from operations.slide import slide
from operations.spice_mix import add_spoonful
from operations.stir_fry import feed_board, stir_layer, sweep

PASTE = '#ac3818'
STOCK = '#b9561f'
STOCK_Z = 1.55
ONION = '#f9e3a8'
TURN = 3.78


def station(view, heat=Heat.MEDIUM):
    pan = fry_pan(heat)
    layer = group('Pan contents')
    layer['wall'] = pan['wall']
    camera((-.9, 1, 3.18), 63, 43 if view == 'main' else 56)
    return layer


def _spots(rows, cols):
    rng = Random(546)
    for i in range(rows*cols):
        row, col = divmod(i, cols)
        x = (row-(rows-1)/2)*5.97+rng.uniform(-1.45, 1.45)
        y = (col-(cols-1)/2)*(21/cols)+rng.uniform(-.89, .89)
        yield row, col, x, y, rng.uniform(-2.87, 2.87)


def _onions(layer, adding):
    if adding:
        poses = feed_board(layer, 14, 46, travel=13.16)
        pulp = tint(ONION, [(44, '#fff8db'), (99, ONION)])
        shader = pulp.node_tree.nodes['Principled BSDF']
        for f, alpha in ((47, 1), (99, .65)):
            shader.inputs['Alpha'].default_value = alpha
            shader.inputs['Alpha'].keyframe_insert(data_path='default_value', frame=f)
    else:
        pulp = translucent('Translucent onion', ONION, .65)
    edge = finish('Onion skin', '#d2ac61', .24)
    for i, (row, col, x, y, yaw) in enumerate(_spots(3, 7)):
        piece = onion_strip(i)
        piece.parent = layer
        piece['role'] = 'soft'
        piece.data.materials[0] = pulp
        piece.data.materials[1] = edge
        piece.location = (x, y, FLOOR+.18)
        piece.rotation_euler.z = yaw
        if adding:
            release = 14+row*14+col%4
            slide(piece, poses, release, 2.42+row*4.85, (col-3)*1.42, .24, 0,
                  (x, y, FLOOR+.24), yaw, 2.39)
            scale_at(piece, release+10, (1,)*3)
            key(piece, 102, (x, y, FLOOR+.18))
        scale_at(piece, 102, (1, 1, .74))


def _mushrooms(layer, adding):
    if adding:
        poses = feed_board(layer, 13, 43, travel=13.16)
        flesh = tint(FLESH, [(46, '#ffefce'), (98, FLESH)])
        skin = tint(SKIN, [(46, '#ad6035'), (98, SKIN)])
    else:
        flesh, skin = FLESH, SKIN
    for i, (row, col, x, y, angle) in enumerate(_spots(3, 3)):
        x, y = x+1.9*sin(i), y+1.7*cos(i)
        piece = slice_mushroom(f'Pan mushroom {i}', .98, angle, (x, y, 1.04), layer,
                               skin=skin, flesh=flesh)
        piece['role'] = 'soft'
        if adding:
            release = 13+row*14+col
            slide(piece, poses, release, 2.29+row*4.72, (col-1)*3.79, .41, 0,
                  (x, y, 1.15), angle, 2.31)
            scale_at(piece, release+10, (1.14, 1.14, 1.13))
            scale_at(piece, 100, (1,)*3)
            key(piece, 100, (x, y, 1.04))


def vegetables(layer, *, turns=4, adding=None):
    onion = group('Soft onions', parent=layer)
    onion.rotation_euler.z = 0 if adding == 'onion' else TURN
    _onions(onion, adding == 'onion')
    if adding != 'onion':
        _mushrooms(layer, adding == 'mushroom')
    if turns > 1:
        layer.rotation_euler.z = (turns-1)*TURN


def sauce(layer, label, color, level, *, spread=None):
    pool = liquid(cyl(label, (0, 0, 0), 1, 1, color, .034, layer, n=96))
    surface = group('Sauce surface', parent=layer)
    for f in FRAMES:
        z = level(f)
        radius = (14.64+min(.86, z-.56))*(spread(f) if spread else 1)
        scale_at(pool, f, (radius, radius, max(0, z-.54)))
        key(pool, f, (0, 0, (z+.54)/2))
        key(surface, f, (0, 0, z))
    return surface


def _fry(view, stage, start, adding=None):
    pan = station(view)
    if stage <= 2:
        butter_film(pan)
    food = group('Swept ingredients', parent=pan)
    food['wall'] = pan['wall']
    vegetables(group('Sliced vegetables', parent=food), turns=stage-1, adding=adding)
    stir_layer(food, start, 96, TURN)
    sweep(pan, start, 96, TURN, depth=1.17 if stage == 3 else .69)
    sizzle(pan, 28 if stage == 1 else 1, 105, .69)
    pan_steam(pan, warming=stage == 1)
    return food


def sweat_slices(view):
    _fry(view, 1, 58, 'onion')


def fry_mushrooms(view):
    food = _fry(view, 2, 55, 'mushroom')
    sauce(food, 'Mushroom juices', translucent('Released moisture', '#f8cc77', .68),
          lambda f: .54+.71*(ease(f, 24, 57)-ease(f, 59, 97)),
          spread=lambda f: ease(f, 21, 47)-ease(f, 79, 98))
    for x in (-7.36, -.94, 6.8):
        curl = steam(None, x, 1.2, 1.4, 9.84, x)
        scale_at(curl, 31, (0,)*3)
        scale_at(curl, 56, (1,)*3)
        scale_at(curl, 97, (.17,)*3)


def paprika(view):
    food = _fry(view, 3, 79)
    add_spoonful(food, 'Sweet paprika', '#ce3315', -3, -1.96, 13, 1.12, 96, powder=True)
    occupied = []
    for pepper, first in ((False, 32), (True, 54)):
        shake(food, occupied, pepper=pepper, first=first, duration=10, level=1.19)
    for jar in food.children:
        if jar.name in ('Salt shaker', 'Pepper shaker'):
            jar.parent = food.parent
            arrival = 39 if jar.name == 'Pepper shaker' else 17
            clear = (42, jar.location.y, jar.location.z)
            key(jar, arrival-8, clear)
            key(jar, arrival+53, clear)
    sauce(food, 'Paprika butter', tint('#cd6e25', [(58, '#fabc37'), (96, '#cd6e25')]), lambda f: .61)


def fry_paste(view):
    food = _fry(view, 4, 46)
    add_spoonful(food, 'Tomato paste', '#9d1c0d', 1.74, -.79, 21, .89, 83)
    sauce(food, 'Seasoned butter', tint(PASTE, [(42, '#cd6e25'), (92, PASTE)]),
          lambda f: .61+.21*ease(f, 47, 96))


def deglaze(view):
    pan = station(view, Heat.TO_LOW)
    layer = group('Softening vegetables', parent=pan)
    vegetables(layer)

    def level(f):
        return .82+(STOCK_Z-.82)*ease(f, 44, 94)

    broth = tint(STOCK, [(39, PASTE), (93, STOCK)])
    sauce(pan, 'Pan stock', broth, level)
    jug_pour((2.73, 0, 15.37), level, start=39, end=89, color='#e5a749', contact=40, approach=14)
    for f in range(44, 95):
        key(layer, f, (0, 0, .34*ease(f, 44, 94)))
    pan_steam(pan, warming=False)


def cover_skillet(view):
    pan = station(view, Heat.LOW)
    layer = group('Braised mushrooms', (0, 0, .34), pan)
    vegetables(layer)
    surface = sauce(pan, 'Pan stock', STOCK, lambda f: STOCK_Z)
    simmer(surface, gentle=True)
    lid = skillet_lid()
    key(lid, 1, (52, 0, 15.72))
    key(lid, 24, (0, 0, 11.7))
    key(lid, 39, (0, 0, SKILLET_SEAT))
    plume = steam(lid, -8.225, 5.95, 2, 7.84, .82)
    scale_at(plume, 39, (0,)*3)
    scale_at(plume, 59, (1,)*3)
