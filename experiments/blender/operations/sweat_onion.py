"""Fry pale onion dice in a measured spoonful of oil, stopping before browning."""

from math import atan2, cos, hypot, pi, sin
from random import Random

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.dice import onion_dice
from assets.utensils.transfer import transfer_board
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.materials import tint, translucent
from core.motion import ease, key, scale_at
from core.timing import FRAMES, LAST
from effects.frying import sizzle
from effects.steam import steam
from operations.oil import GOLD
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.spice_mix import pour_tablespoon

FLESH = '#f6e8ac'
LAYERS = '#cf9846'


def _spoonful(pan):
    pool, glints = hot_oil(pan)
    pool.active_material = translucent('Oil film', GOLD, .23)
    pool.active_material.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .18

    def level(f):
        return FLOOR+.07*ease(f, 10, 25)

    pour_tablespoon('Oil', GOLD, (0, 2.35, 13.8), level, 5, 20)
    for f in FRAMES:
        spread = .91*ease(f, 10, 39)**.5
        scale_at(pool, f, (spread, spread, 1))
        key(pool, f, (0, 0, level(f)-.035))
        for glint in glints:
            scale_at(glint, f, (spread, spread, 1))


def _board_x(frame):
    return -3.64+.51*max(0, frame-40)


def _slide_board():
    board = transfer_board()
    poses = {}
    for f in range(1, 84):
        reach, leave = ease(f, 28, 39), ease(f, 70, 83)
        tilt = .32*reach+.18*ease(f, 40, 69)-.47*leave
        x = _board_x(f)+36*(1-reach)+15*leave
        lip = Vector((x, 0, 7.18))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _sweat(raw, cooked):
    surface = tint(cooked, [(53, raw), (101, cooked)])
    sockets = surface.node_tree.nodes['Principled BSDF'].inputs
    for f, alpha, rough in ((54, 1, .52), (101, .55, .19)):
        for name, value in (('Alpha', alpha), ('Roughness', rough)):
            sockets[name].default_value = value
            sockets[name].keyframe_insert(data_path='default_value', frame=f)
    return surface


def onions(pan, *, settled=False):
    """Keep the same soft dice and final stir pattern in the next shot."""
    poses = None if settled else _slide_board()
    if settled:
        pulp = translucent('Soft onion', FLESH, .55)
        peel = translucent('Soft edges', LAYERS, .55)
    else:
        pulp = _sweat('#f6f7e9', FLESH)
        peel = _sweat('#e0e5c4', LAYERS)
    rng = Random(865)
    # The moving board passes across the pan. Each lane continues down
    # the slope and leftwards through the air, never back under the board.
    for row in range(8):
        for col in range(7):
            piece = onion_dice(pulp=pulp, peel=peel)
            piece['inside'] = pan['wall']
            release = 40+row*4+col%2
            x = _board_x(release)-4.39+rng.uniform(-.26, .26)
            y = (col-3)*2.12+rng.uniform(-.35, .35)
            yaw = rng.uniform(-.81, .81)
            lane = (col-3)*1.48+rng.uniform(-.06, .06)
            if poses:
                slide(piece, poses, release, 1.06+row*1.78, lane, .56, 0,
                      (x, y, FLOOR+.56), yaw, clearance=.94)
            else:
                piece.parent = pan
            radius, angle = hypot(x, y), atan2(y, x)
            for f in (LAST,) if settled else range(release+10, LAST+1):
                move = ease(f, max(release+10, 64), 100)
                soft = ease(f, release+10, 101)
                a = angle-(4.91-.17*radius)*move
                r = radius+move*(1.12+.32*sin(4*angle+radius))
                h = 1-.49*soft
                key(piece, f, (r*cos(a), r*sin(a), FLOOR+.56*h), (0, 0, yaw-4.7*move))
                scale_at(piece, f, (1-.08*soft, 1-.12*soft, h))


def _turn():
    blade = wooden_turner()
    for f in range(53, LAST+1):
        approach = 1-ease(f, 53, 61)
        lift = ease(f, 96, LAST)
        rise = 1-ease(f, 60, 65)+lift
        turn = ease(f, 64, 100)
        a = pi-4.05*turn
        radius = 6.52-2.66*sin(pi*turn)
        key(blade, f, (radius*cos(a)-28*approach+9*lift, radius*sin(a)-6*rise, .62+7*rise),
            (.29, 0, a-.38))


def sweat_onion(view, *, tablespoons=1):
    pan = skillet()
    pan.rotation_euler.z = 1.07
    skillet_hob(pan, Heat.MEDIUM)
    _spoonful(pan)
    if tablespoons == 2:
        pour_tablespoon('Oil', GOLD, (1.3, -6.8, 15.6), lambda f: FLOOR+.07*ease(f, 10, 25), 9, 24)
    onions(pan)
    _turn()
    sizzle(pan, 50, LAST+1, .63)
    for x, y in ((-6.7, 3.2), (-2.8, 4.65), (2.12, 4.42)):
        vapor = steam(None, x, y, .94, 8.82, x)
        scale_at(vapor, 55, (0,)*3)
        scale_at(vapor, 94, (1,)*3)
    camera((-1.4, .54, 3.38), 56 if view == 'main' else 59, 44 if view == 'main' else 60)
