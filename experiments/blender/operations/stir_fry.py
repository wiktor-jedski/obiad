"""Load a wide skillet, stir-fry aromatics and fold in cooked pieces."""

from math import cos, pi, sin, tau
from random import Random

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.dice import minced_garlic, onion_dice
from assets.utensils.transfer import transfer_board
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import LAST
from effects.frying import pan_steam, sizzle
from operations.preheat import skillet_hob
from operations.slide import slide


def fry_station(view, *, heating=False):
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    hot_oil(pan)
    pan_steam(pan, warming=heating)
    camera((.5, 3.8, 3.72), 62, 43 if view == 'main' else 53, 32)
    return pan


def feed_board(pan, start, end, *, travel=0, height=10.4, approach=1):
    """Sweep the lip back while the load slides forward; clear the pan before stirring."""
    board = transfer_board(pan)
    poses = {}
    for f in range(1, end+18):
        reach, leave = ease(f, approach, start), ease(f, end+2, end+17)
        tilt = .41*reach+.12*ease(f, start, end)-.46*leave
        x = 4+(10 if approach == 1 else 45)*(1-reach)+39*leave+travel*(ease(f, start, end)-.5)
        lip = Vector((x, 0, height+.67*(1-reach+leave)))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def sweep(pan, start, end, arc, *, angle=0, depth=.67):
    """Sweep from the front towards the right, with the working edge in the food."""
    paddle = wooden_turner(pan)
    for f in range(start-16, min(end+14, LAST+1)):
        rise = 1-ease(f, start-16, start)+ease(f, end, min(end+13, LAST))
        a = angle+arc*ease(f, start, end)
        x, y = -.14, -5.39
        key(paddle, f, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)+21*rise**2, depth+22*rise),
            (.24, 0, a-pi/2))


def stir_layer(layer, start, end, angle):
    for f in range(start, end+1):
        key(layer, f, rot=(0, 0, angle*ease(f, start, end)))


def aromatics(pan, *, adding=False):
    layer = group('Browned aromatics', parent=pan)
    flesh, skin, clove = '#cd7c2d', '#924318', '#f4b24e'
    if adding:
        poses = feed_board(pan, 12, 42, travel=10.4)
        flesh = tint(flesh, [(44, '#ffe8dd'), (69, '#f7be78'), (99, flesh)])
        skin = tint(skin, [(44, '#b65493'), (71, '#cc814a'), (99, skin)])
        clove = tint(clove, [(44, '#fff0bd'), (94, clove)])
    rng = Random(231)
    spots = [(r+rng.uniform(-.45, .45), tau*i/n+rng.uniform(-.062, .062))
             for n, r in ((17, 10.74), (13, 7.45), (8, 4.42), (2, 1.53)) for i in range(n)]
    spots.sort(key=lambda p: p[0]*cos(p[1]))
    for row in range(0, len(spots), 5):
        spots[row:row+5] = sorted(spots[row:row+5], key=lambda p: p[0]*sin(p[1]))
    for i, (radius, theta) in enumerate(spots):
        garlic = i%4 == 2
        if garlic:
            piece = minced_garlic(layer)
            piece.active_material = mat(clove)
            piece['role'] = 'soft'
        else:
            piece = onion_dice(layer, pulp=flesh, peel=skin)
        height = .325 if garlic else .56
        turn = rng.uniform(-1.46, 1.46)
        if adding:
            row, col = divmod(i, 5)
            slide(piece, poses, 12+row*4+col%3, 1.01+row*1.78, (col-2)*2.09, height, 0,
                  (radius*cos(theta), radius*sin(theta), FLOOR+height), turn)
        for f in range(53, LAST+1, 2) if adding else (1,):
            wilt = ease(f, 52, 98) if adding else 1
            move = ease(f, 56, 95) if adding else 1
            a = theta+4.4*move*(.55 if radius > 9 else 1)
            z = FLOOR+height*(1-.48*wilt)
            key(piece, f, (radius*cos(a), radius*sin(a), z), (0, 0, turn+4.4*move))
            scale_at(piece, f, (1-.08*wilt, 1-.12*wilt, 1-.48*wilt))
    return layer


def brown_aromatics(view):
    pan = fry_station(view, heating=True)
    aromatics(pan, adding=True)
    sweep(pan, 56, 95, 4.4)
    sizzle(pan, 27, LAST, FLOOR+.13)
