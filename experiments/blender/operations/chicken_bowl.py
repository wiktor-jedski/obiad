"""Trim a breast before the grid cut, slide the dice into a clean bowl and toss."""

from math import cos, pi, sin, sqrt

import bpy

from assets.cookware.batter_bowl import FLOOR, batter_bowl
from assets.ingredients.curry_chicken import COATED, RAW, coat, cube, tendon
from assets.ingredients.dice import onion_dice
from core.camera import camera
from core.materials import mat
from core.motion import ease, key
from core.primitives import group
from operations.crosscuts import stroke
from operations.grid_dice import dice_in_strips
from operations.prep_sequence import _retime, sequence
from operations.slide import slide
from operations.spice_flight import sprinkle
from operations.spoon_work import stirring_spoon
from operations.stir_fry import feed_board

MEAT = 60
ONION = 30


def _trim_and_dice(view):
    previous = set(bpy.data.actions)
    dice_in_strips(view, chicken=True)
    for animation in set(bpy.data.actions)-previous:
        _retime(animation, 19, 105)
    knife = bpy.data.objects['Chef']
    seam = tendon()
    y = -6.84
    stroke(knife, 9, (-1.35, y), 0, 3.2, 4.74, 14)
    key(seam, 9, (-1.35, y, 0))
    key(seam, 15, (-1.35, -9.48, 0))
    key(seam, 23, (10, -11.53, 0))
    key(seam, 32, (14.33, -11.53, 0))
    cam = bpy.context.scene.camera
    cam.data.ortho_scale = 49


def bowl_site(i):
    layer, slot = divmod(i, 30)
    r = 5.94*sqrt((slot+.5)/30)
    a = 2.4*slot+.31*layer
    return r*cos(a), r*sin(a), FLOOR+1.88*layer


def _to_bowl(view):
    bowl = batter_bowl()
    load = group('Moist chicken dice', parent=bowl)
    load['role'] = 'soft'
    poses = feed_board(bowl, 21, 72, height=11.4, travel=6)
    for name, shade in (('Maple', '#e0eeee'), ('Carving groove', '#c05858')):
        for part in bpy.data.objects:
            if part.name.startswith(name) and part.parent.name.startswith('Maple board'):
                part.active_material = mat(shade)
    sites = sorted(range(MEAT), key=lambda i: (i//30, bowl_site(i)[0]))
    for n, i in enumerate(sites):
        level, slot = divmod(n, 30)
        row, col = divmod(slot, 5)
        piece = cube(load, i)
        slide(piece, poses, 21+row*9+col%2, 1.4+row*2.15, (col-2)*1.95,
              level*1.88, 0, bowl_site(i), .39*sin(i*1.72), 1.04)
    camera((6, 0, 8.4), 41, 47 if view == 'main' else 62, 9)


def prepare(view):
    sequence(view, (71, _trim_and_dice), (105, _to_bowl))


def _toss(piece, i, start, end):
    x, y, z = start
    for f in range(77, 106):
        t = ease(f, 77, 102)
        a = 4.6*t+.43*sin(i)*sin(pi*t)
        u, v, w = end
        dx = x+(u-x)*t
        dy = y+(v-y)*t
        lift = (.49+.36*sin(i))*sin(pi*t)
        key(piece, f, (dx*cos(a)-dy*sin(a), dx*sin(a)+dy*cos(a), z+(w-z)*t+lift),
            (lift*.28, lift*.14, .39*sin(i*1.72)+a))


def season(view):
    bowl = batter_bowl()
    load = group('Chicken and onion', parent=bowl)
    load['role'] = 'soft'
    colors = coat(RAW, COATED, 76, 100)
    for i in range(MEAT):
        piece = cube(load, i, colors)
        p = bowl_site(i)
        _toss(piece, i, p, (p[0], p[1], p[2]+(.75 if i >= 30 and i%2 else 0)))
    source = group('Onion board', parent=bowl)
    source.rotation_euler.z = pi
    poses = feed_board(source, 7, 23, height=11, travel=5)
    for i in range(ONION):
        row, col = divmod(i, 5)
        piece = onion_dice(source, pulp='#fff3ce', peel='#f4d18c')
        x, y, z = bowl_site(i+60)
        slide(piece, poses, 7+3*row+col%2, 1.2+row*2.12, (col-2)*2, .56, 0,
              (x, y, z+.47), .39*sin(i*1.72), 1)
        _toss(piece, i, (x, y, z+.47), (x, y, z+.47-(1.96 if i%2 else .21)))
    sprinkle('Salt', '#fffef3', 32, (2.8, 3.2, 5.48), 16.4, dissolve=49)
    sprinkle('Curry', '#e78b11', 50, (-1.2, -1.15, 5.48), 13, dissolve=31)
    sprinkle('Pepper', '#372216', 68, (1.43, -5.26, 5.48), 13, dose=.25)
    spoon = stirring_spoon(78, 100, height=3.36, path=(3.24, 3.38), retreat=(0, 9))
    mount = group('Mixing spoon approach')
    spoon.parent = mount
    key(mount, 66, (0, 27, 8))
    key(mount, 76, (0, 0, 0))
    camera((0, 0, 7.24), 37, 51 if view == 'main' else 67, 6)
