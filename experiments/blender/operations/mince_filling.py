"""Build up a translucent onion base for a loose meat stuffing."""

from math import cos, sin, sqrt
from random import Random

from mathutils import Vector

from assets.cookware.skillet import FLOOR
from assets.ingredients.courgette import shred
from assets.ingredients.dice import onion_dice
from assets.ingredients.garlic import crushed
from assets.ingredients.seasoning import seasoning_flake, seasoning_mound
from assets.utensils.tablespoon import tablespoon
from core.materials import mat, translucent
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import cyl, group
from effects.frying import sizzle
from effects.liquids import liquid
from operations.brown_mince import bed, fry
from operations.garlic_press import squeeze
from operations.seasoning import _tip_spoon, shake
from operations.slide import slide
from operations.stir_fry import feed_board, fry_station, stir_layer, sweep
from operations.sweat_onion import FLESH, LAYERS, _sweat, _turn


def _base(pan, adding=False):
    onions = group('Sweated onion', parent=pan)
    if adding:
        poses = feed_board(pan, 12, 46, travel=13, height=8.2)
        flesh = _sweat('#ffffef', FLESH)
        layers = _sweat('#e0e5c4', LAYERS)
    else:
        flesh = translucent('Sweated flesh', FLESH, .55)
        layers = translucent('Sweated layers', LAYERS, .55)
    rng = Random(839)
    for i in range(56):
        row, col = divmod(i, 7)
        piece = onion_dice(onions, pulp=flesh, peel=layers)
        x = (row-3.5)*2.22+rng.uniform(-.6, .6)
        y = (col-3)*2.42+rng.uniform(-.46, .46)
        yaw = rng.uniform(-1.5, 1.5)
        release = 12+row*4+col%3
        if adding:
            slide(piece, poses, release, 1.12+row*1.73, (col-3)*1.45, .56, 0,
                  (x, y, FLOOR+.56), yaw, clearance=.93)
        for f in range(54, 102, 2) if adding else (101,):
            angle = (.015*(x*x+y*y)-4.5)*ease(f, 64, 100)
            wilt = ease(f, 53, 100)
            h = 1-.49*wilt
            key(piece, f if adding else 1, (x*cos(angle)-y*sin(angle), x*sin(angle)+y*cos(angle),
                                            FLOOR+.56*h), (0, 0, yaw+angle))
            scale_at(piece, f if adding else 1, (1-.08*wilt, 1-.12*wilt, h))
    return onions


def soften(view):
    pan = fry_station(view, heating=True)
    _base(pan, True)
    _turn()
    sizzle(pan, 24, 106, FLOOR+.13)


_PRESS = (-5.25, 0, .85)
_ARC = -4.05
_BATCH = {'floor': .65, 'radius': 12.8, 'count': 240}


def _garlic(parent, *, adding=False):
    base = _base(parent)
    paste = squeeze(_PRESS, 1, 53) if adding else crushed(_PRESS)
    paste.parent = base
    for f in range(64, 101) if adding else (100,):
        t = ease(f, 64, 100)
        frame = f if adding else 1
        scale_at(paste, frame, (1+.72*t, 1+1.6*t, 1-.7*t))
        key(paste, frame, (-5.25, 0, .85-.17*t))
        key(base, frame, rot=(0, 0, _ARC*t))
    return base


def garlic(view):
    pan = fry_station(view)
    _garlic(pan, adding=True)
    _turn()
    sizzle(pan, 1, 106, .68)


def _enter_turner(pan, start):
    # Keep the tip outside the frame until the board has nearly cleared.
    turner = next(child for child in pan.children if child.name == 'Wooden turner')
    approach = group('Turner approach', parent=pan)
    turner.parent = approach
    key(approach, start-16, (0, 7, 6))
    key(approach, start-9, (0, 0, 0))


def brown(view):
    pan = fry_station(view)
    onions = _garlic(pan)
    fry(pan, **_BATCH)
    _enter_turner(pan, 50)
    for f in range(51, 99):
        key(onions, f, rot=(0, 0, _ARC+4.7*ease(f, 51, 98)))


def _squash(pan, *, adding):
    mixture = group('Meat and vegetables', parent=pan)
    key(_garlic(mixture), 1, rot=(0, 0, _ARC+4.7))
    bed(mixture, **_BATCH)
    if adding:
        poses = feed_board(pan, 14, 41, travel=11.6)
    rng = Random(489)
    for i in range(108):
        row, lane = divmod(i%36, 9)
        piece = shred(mixture, i)
        x = (row-1.5)*3.95+rng.uniform(-1.6, 1.6)
        y = (lane-4)*2+rng.uniform(-.72, .72)
        angle = rng.uniform(-3, 3)
        z = 1.83+.24*(i//36)
        if adding:
            slide(piece, poses, 14+row*7+lane%3+i//36, 2+row*3.47, (lane-4)*1.13,
                  .16+.35*(i//36), 0, (x, y, z), angle, clearance=1.86)
        for f in range(53, 102, 2) if adding else (101,):
            t = ease(f, 53, 98)
            a = (.017*(x*x+y*y)-1.4)*t
            frame = f if adding else 1
            key(piece, frame, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), z+(.97+.34*(i%3)-z)*t),
                (0, 0, angle+2*a))
            scale_at(piece, frame, (1-.22*t, 1, 1-.23*t))
    if adding:
        stir_layer(mixture, 55, 96, 4.62)
        sweep(pan, 55, 96, 4.62)
        _enter_turner(pan, 55)
    else:
        mixture.rotation_euler.z = 4.62
    return mixture


def reduce(view):
    pan = fry_station(view)
    _squash(pan, adding=True)
    juices = liquid(cyl('Vegetable juices', (0, 0, 0), 14, 1, translucent('Pan liquid', '#e4bd63', .67), .09, pan))
    for f in range(1, 106):
        depth = .06+.92*(ease(f, 25, 61)-ease(f, 64, 105))
        key(juices, f, (0, 0, FLOOR+depth/2))
        scale_at(juices, f, (1, 1, depth))
    sizzle(pan, 36, 100, 1.58)


def season(view):
    pan = fry_station(view)
    _squash(pan, adding=False)
    sizzle(pan, 1, 42, 1.59)
    occupied = []
    for first, pepper in ((15, False), (40, True)):
        shake(pan, occupied, pepper=pepper, level=1.73, first=first, duration=12,
              surface=lambda x, y: 1.78)
    travel = group('Seasoning approach')
    spoon = tablespoon(travel)
    herbs = seasoning_mound(spoon)
    colors = ('#6f8131', '#456228', '#96a044')
    for i, leaf in enumerate(herbs.children):
        leaf.active_material = mat(colors[i%3])
    poses = _tip_spoon(spoon, herbs)
    for frame, x in ((53, 18), (62, 0), (96, 0), (105, 18)):
        key(travel, frame, (x, 0, 0))
    rng = Random(913)
    for i in range(54):
        release = 79+i//4
        pos, rot = poses[release]
        start = pos+rot @ Vector((rng.uniform(-1.85, 1.85), -1.42, .54))
        leaf = seasoning_flake(pan, start, i)
        leaf.active_material = mat(colors[i%3])
        leaf['role'] = 'soft'
        hidden_at(leaf, release-1, True)
        hidden_at(leaf, release, False)
        r = 7.4*sqrt(rng.random())
        end = Vector((2+r*cos(i*2.4), -2+r*sin(i*2.4), 1.83))
        for f in range(12):
            t = f/11
            p = start.lerp(end, t)
            p.z = start.z+(end.z-start.z)*(.25*t+.75*t*t)
            key(leaf, release+f, p, (.54, .39, i+3*t))
