"""Reserve a spoonful of oil and sauté all three chopped aromatics together."""

from math import cos, pi, sin, tau
from random import Random

from assets.appliances.hob import Heat, hob
from assets.cookware.pot import POT_FLOOR, pot
from assets.ingredients.aji import pepper_die
from assets.ingredients.dice import SOFT_PEEL, SOFT_PULP, minced_garlic, onion_dice
from assets.utensils.tablespoon import ASPECT, tablespoon
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key
from core.primitives import group, lathe
from core.timing import FRAMES, LAST
from effects.frying import pan_steam, sizzle
from effects.liquids import liquid
from operations.oil import GOLD
from operations.seasoning import shake
from operations.slide import slide
from operations.spice_mix import sauce_pool, small_pour
from operations.stir_fry import feed_board, stir_layer, sweep

OIL_LEVEL = .99
TURN = 4.36


def _reserve():
    spoon = tablespoon()
    oil = liquid(lathe('Reserved olive oil', [(0, -1.27), (.76, -1.12), (1.34, -.74), (1.7, -.21),
                                         (1.73, -.13), (0, -.13)], GOLD, parent=spoon))
    oil.scale.x = ASPECT
    for f in range(1, 25):
        key(spoon, f, (-5.71-26*ease(f, 4, 24), -7.24, 9.91), (0, 0, pi))


def _spots():
    rng = Random(299)
    spots = [(r+rng.uniform(-.24, .24), tau*i/n+rng.uniform(-.061, .061))
             for n, r in ((19, 7.17), (14, 5.12), (8, 3.19), (1, .61)) for i in range(n)]
    spots.sort(key=lambda p: p[0]*cos(p[1]))
    for i in range(0, len(spots), 7):
        spots[i:i+7] = sorted(spots[i:i+7], key=lambda p: p[0]*sin(p[1]))
    return spots


def fried_vegetables(pan, *, adding=False):
    layer = group('Sofrito', parent=pan)
    layer['role'] = 'soft'
    pulp, peel, clove = SOFT_PULP, SOFT_PEEL, '#ffc65a'
    if adding:
        poses = feed_board(pan, 23, 45, travel=8.21, height=10.63)
        pulp = tint(pulp, [(42, '#ffe8dd'), (79, SOFT_PULP)])
        peel = tint(peel, [(47, '#c66091'), (79, SOFT_PEEL)])
        clove = tint(clove, [(44, '#fff0bd'), (79, '#ffc65a')])
    for i, (radius, theta) in enumerate(_spots()):
        if i%7 < 3:
            piece, depth = onion_dice(layer, pulp=pulp, peel=peel), .56
        elif i%7 < 6:
            piece, depth = pepper_die(layer, (0, 0, 0)), .035
        else:
            piece, depth = minced_garlic(layer), .325
            piece.active_material = mat(clove)
        target = radius*cos(theta), radius*sin(theta), POT_FLOOR+depth+(.13 if i%7 < 3 else .29)
        yaw = 1.42*sin(i*3.48)
        if adding:
            row, col = divmod(i, 7)
            slide(piece, poses, 23+4*row+col%3, 1.48+2.28*row, (col-3)*1.59,
                  depth, 0, target, yaw, .97)
            # The outer ring moves less than the food pressed by the turner.
            for f in range(56, 77, 2):
                a = theta-(radius-2)*.49*ease(f, 56, 76)
                key(piece, f, (radius*cos(a), radius*sin(a), target[2]))
        else:
            theta -= (radius-2)*.49
            piece.location = radius*cos(theta), radius*sin(theta), target[2]
            piece.rotation_euler.z = yaw
    if adding:
        stir_layer(layer, 56, 76, TURN)
    else:
        layer.rotation_euler.z = TURN
    return layer


def fry(view):
    pan = pot(0)
    hob(pan, Heat.MEDIUM)
    _reserve()
    bowl = small_pour('Olive oil', GOLD, (-5.22, .58, 11.64), lambda f: .56+.43*ease(f, 13, 30),
                      8, 25, height=2.93, width=.87, offset=-3.6)
    bowl.parent = group('Empty oil bowl')
    key(bowl.parent, 28, (0, 0, 0))
    key(bowl.parent, 47, (-24, 0, 0))
    sauce_pool(pan, GOLD, OIL_LEVEL, 8.67, 13, 30)
    fried_vegetables(pan, adding=True)
    sizzle(pan, 29, LAST, OIL_LEVEL)
    sweep(pan, 55, 74, TURN)
    pan_steam(pan, warming=True)
    spices = group('Seasoning pass', parent=pan)
    spices['wall'] = pan['wall']
    key(spices, 53, (20, 0, 27))
    key(spices, 59, (7, 0, 19))
    key(spices, 67, (0, 0, 0))
    sites = []
    shake(spices, sites, pepper=False, first=73, duration=4, level=1.68)
    shake(spices, sites, pepper=True, first=90, duration=4, level=1.68)
    cam = camera((0, 0, 6.37), 51, 60 if view == 'main' else 68)
    start = cam.location.copy()
    for f in FRAMES:
        close = ease(f, 41, 65)
        key(cam, f, (4.11*close, start.y, start.z+.74*close))
        cam.data.ortho_scale = 51-10*close
        cam.data.keyframe_insert('ortho_scale', frame=f)
