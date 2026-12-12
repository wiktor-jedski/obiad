"""Sauté in an enamel pot. Positions are pot-local, in centimetres."""

from math import cos, pi, sin, tau
from random import Random

from mathutils import Vector

from assets.appliances.hob import Heat, hob
from assets.cookware.pot import pot
from assets.ingredients.buckwheat import GROAT_COLORS
from assets.ingredients.dice import SOFT_PEEL, SOFT_PULP, minced_garlic, onion_dice
from assets.ingredients.mushroom import FLESH, SKIN
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.timing import LAST
from effects.frying import pan_juices, pan_steam, sizzle
from operations.oil import oil
from operations.pan_ingredients import aromatics
from operations.seasoning import shake, spoon_seasoning
from operations.slide import pour_grains, slide, tip_board

PAN_X = -5.3


def _pan(heat):
    pan = pot(PAN_X)
    hob(pan, heat)
    return pan


def _finish(pan, view, *, warming):
    pan_steam(pan, warming=warming)
    camera((.15, 0, 7.83), 46, 53 if view == 'main' else 60)


def _stir(pan):
    paddle = wooden_turner(pan)
    for f in range(38, LAST+1):
        rise = 1-ease(f, 38, 58) + ease(f, 86, LAST)
        theta = 2.98-3.93*ease(f, 56, 95)
        key(paddle, f, (3.62*cos(theta), 3.62*sin(theta)+10*rise, .81+24*rise),
            (.36, 0, theta))


def _onion(pan, *, adding):
    rng = Random(305)
    if adding:
        scatter = Random(107)
        positions = tip_board(pan, 17, 41)
        _stir(pan)
        pulp = tint(SOFT_PULP, [(46, '#ffe8dd'), (99, SOFT_PULP)])
        peel = tint(SOFT_PEEL, [(48, '#b65493'), (101, SOFT_PEEL)])
    else:
        pulp, peel = SOFT_PULP, SOFT_PEEL
    spots = [(r, 2.98+i*tau/n) for n, r in ((13, 6.36), (9, 4.29), (5, 1.98))
             for i in range(n) if i or n == 13]
    spots.sort(key=lambda pair: pair[0]*cos(pair[1]))
    for row in range(0, len(spots), 5):
        spots[row:row+5] = sorted(spots[row:row+5], key=lambda pair: pair[0]*sin(pair[1]))
    for i, (radius, theta) in enumerate(spots):
        piece = onion_dice(pan, pulp=pulp, peel=peel)
        turn = rng.uniform(-1.4, 1.4)
        lag = .34+.03*sin(theta) if radius > 6 else 1
        radius += rng.uniform(-.24, .24)
        theta += rng.uniform(-.067, .067)
        if adding:
            row, col = divmod(i, 5)
            slide(piece, positions, 17+row*5+col, 1.48+row*2.39+scatter.uniform(-.17, .17),
                  (col-2)*1.99+scatter.uniform(-.14, .14), .56, scatter.uniform(-.35, .35),
                  (radius*cos(theta), radius*sin(theta), 1.21), turn)
        for f in range(51, LAST+1, 2) if adding else (1, 73, 99):
            soft = ease(f, 47, 100) if adding else 1
            move = ease(f, 56, 95) if adding else 1
            a = theta-3.93*move*lag
            z = 1.21-.337*soft
            if not adding:
                z -= .108*ease(f, 56, 96)
            key(piece, f, (radius*cos(a), radius*sin(a), z), (0, 0, turn-3.93*move))
            scale_at(piece, f, (1-.087*soft, 1-.17*soft, 1-.61*soft))
    if adding:
        sizzle(pan, 30, LAST+1, .696)


def _slide_mushrooms(poses, slices):
    for i, index in enumerate((0, 3, 1, 5, 2, 4)):
        piece = slices[index]
        piece['role'] = 'soft'
        x, y, _ = piece.location
        row, side = divmod(i, 2)
        release = 18+12*row+4*side
        slide(piece, poses, release, 2.44+4.78*row, (side*2-1)*2.98, .49, .03,
              (x, y, 1.55), piece.rotation_euler.z, 2.34)
        scale_at(piece, release+10, (1.11, 1.16, 1.36))
        scale_at(piece, 96, (1,)*3)
        key(piece, 96, (x, y, 1.66))


def _slide_garlic(pan, poses, garlic):
    # Pale garlic between the two rows of slices; a few pieces stay above the juices.
    for i in range(8):
        if i < len(garlic):
            obj = garlic[i]
            end = obj.location.copy()
            angle = obj.rotation_euler.z
        else:
            obj = minced_garlic(pan)
            end = Vector((i-6, 3.49-(i%3)*3, .92))
            angle = .62*i
        obj['role'] = 'soft'
        release = 17+4*i
        slide(obj, poses, release, 1.16+1.58*i, 0, .47, 0,
              (end.x, end.y, 1.25), angle)
        scale_at(obj, release+10, (1.37, 1.38, 1.43))
        scale_at(obj, 93, (1,)*3)
        key(obj, 95, end)


def _leaf_fall(leaf):
    end = leaf.location.copy()
    for f in range(35, 67):
        t = (f-35)/31
        fall = 27*(1-t)+8*(1-ease(t, 0, .45))
        pos = end + Vector((-5.38*(1-t)+2.32*sin(3*pi*t), .9*sin(2*pi*t), fall))
        key(leaf, f, pos, (.22*sin(3*pi*t), .26*sin(t*tau), .79+1.24*sin(2.5*pi*t)*(1-t)))


def heat_oil(view):
    pan = _pan(Heat.TO_MEDIUM)
    oil(pan, origin=(PAN_X+3., 0, 12.5))
    _finish(pan, view, warming=True)


def soften_onion(view):
    pan = _pan(Heat.MEDIUM)
    oil(pan)
    _onion(pan, adding=True)
    _finish(pan, view, warming=True)


def cook_mushrooms(view):
    pan = _pan(Heat.MEDIUM)
    oil(pan)
    _onion(pan, adding=False)
    skin = tint(SKIN, [(55, '#a86344'), (96, SKIN)])
    flesh = tint(FLESH, [(55, '#fff0d5'), (96, FLESH)])
    food = aromatics(pan, seasoned=False, skin=skin, flesh=flesh)
    poses = tip_board(pan, 18, 46)
    _slide_mushrooms(poses, food.slices)
    _slide_garlic(pan, poses, food.garlic)
    pan_juices(pan, food.bed)
    sizzle(pan, 58, LAST, 1.28)
    _finish(pan, view, warming=True)


def season(view):
    pan = _pan(Heat.MEDIUM)
    food = aromatics(pan, seasoned=False)
    occupied = [(o.location.x, o.location.y, r) for o, r in
                zip(food.slices, (2.02, 1.78, 1.8, 2.44, 2.06, 2.02))]
    occupied.extend((o.location.x, o.location.y, .64) for o in food.garlic)
    shake(pan, occupied, pepper=False)
    shake(pan, occupied, pepper=True)
    _finish(pan, view, warming=False)


def add_grains(view):
    pan = _pan(Heat.MEDIUM)
    raw_colors = ('#c17940', '#824625', '#e3a060')
    grains = tuple(tint(color, [(28, raw), (54, color)]) for color, raw in zip(GROAT_COLORS, raw_colors))
    food = aromatics(pan, seasoned=True, kernel_materials=grains)
    pour_grains(pan, food.kernels)
    _leaf_fall(food.leaf)
    spoon_seasoning(pan, food.seasoning)
    _finish(pan, view, warming=False)
