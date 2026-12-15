"""Slide the diced vegetables and divided florets together into a hot skillet."""

from math import cos, sin, sqrt, tau
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.broccoli import floret
from assets.ingredients.dice import onion_dice
from assets.ingredients.red_pepper_dice import red_die
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from core.primitives import group
from effects.frying import pan_steam, sizzle
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.stir_fry import feed_board, sweep

FRY_TURN = 4.31
RICE_TURN = 3.78
FOLD_TURN = 2.65
DRY = 1.52
COOKED = 2.53


def station(view, *, heat=Heat.MEDIUM):
    pan = skillet()
    if heat:
        skillet_hob(pan, heat)
    camera((3, 5, 3.8), 68, 40 if view == 'main' else 50, 20)
    return pan


def _spots():
    # Keep a wider pocket at each of the six forks for the stems and buds.
    rng = Random(247)
    forks = [(r*cos(i*tau/6), r*sin(i*tau/6)) for i, r in enumerate((5, 10, 7, 9, 6, 10))]
    dice = []
    for i in range(196):
        r = 13.46*sqrt(i/196)
        a = i*2.399963+rng.uniform(-.026, .026)
        x, y = r*cos(a), r*sin(a)
        if all((x-u)**2+(y-v)**2 > 6.7 for u, v in forks):
            dice.append((x, y))
    return sorted(forks), sorted(dice)


def vegetables(pan, *, fry=False, level=None, rotate=0):
    layer = group('Broccoli and dice', parent=pan)
    layer['role'] = 'soft'
    layer.rotation_euler.z = rotate
    if fry:
        poses = feed_board(pan, 12, 42, travel=11.4)
    flesh = tint('#ffefdf', [(48, '#ffefdf'), (98, '#efbc78')]) if fry else '#efbc78'
    rims = tint('#f6ddb0', [(48, '#f6ddb0'), (98, '#cf8838')]) if fry else '#cf8838'
    forks, dice = _spots()
    for i, (x, y) in enumerate(forks+dice):
        large = i < len(forks)
        pepper = not large and i%3 != 1
        if large:
            part = group('Divided fork', parent=layer)
            side = 1 if i%2 else -1
            crown = floret(part, side, i, cooked=False)
            crown.location = (-side*1.29, -2.96, 0)
            row, col = divmod(i, 2)
            bx, by = 2.64+4.32*row, (col-.5)*5.64
            release = 17+row*11+col*2
            dz, above = 0, 1.78
        else:
            part = red_die(layer, (0, 0, 0)) if pepper else onion_dice(layer, pulp=flesh, peel=rims)
            lane, shelf = divmod(i-6, 2)
            row, col = divmod(lane, 8)
            bx, by = .97+row*1.42, (col-3.5)*1.32
            release = 12+3*row+col%3+shelf
            dz, above = (0 if pepper else .56), .87*shelf
        turn = i*1.746
        arc = FRY_TURN*(1-.28*(x*x+y*y)/196)
        if fry:
            slide(part, poses, release, bx, by, dz+above, 0, (x, y, FLOOR+dz), turn,
                  clearance=1.42 if large else .89)
        for f in (range(53, 100, 2) if fry else range(1, 106, 4) if level else (1,)):
            a = arc*ease(f, 54, 97) if fry else arc
            base = level(f) if level else FLOOR
            z = max(FLOOR, base-(.8 if large else .16))+dz
            key(part, f, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), z), (0, 0, a+turn))
    return layer


def stir_fry(view):
    pan = station(view)
    hot_oil(pan)
    vegetables(pan, fry=True)
    sweep(pan, 54, 97, FRY_TURN)
    paddle = next(obj for obj in pan.children if obj.name == 'Wooden turner')
    key(paddle, 36, (0, 20, 33))
    pan_steam(pan, warming=True)
    sizzle(pan, 25, 105, FLOOR+.18)
