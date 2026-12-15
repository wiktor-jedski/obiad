"""Dress black bean stew with pepper sauce, citrus and fresh parsley."""

from math import hypot, pi, sin
from random import Random

import bpy

from assets.cookware.plate import FLOOR, plate
from assets.ingredients.black_beans import beans
from assets.ingredients.citrus import WIDTH, orange_bite
from assets.ingredients.herbs import parsley
from assets.ingredients.pork import sausage_slice
from assets.ingredients.pork_shoulder import cube
from assets.ingredients.rice import cooked_rice
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, key, scale_at
from core.primitives import ball, group, lathe
from core.timing import FRAMES
from effects.liquids import liquid
from effects.steam import steam
from operations.slide import slide
from operations.spice_mix import pour_tablespoon
from operations.stir_fry import feed_board

SAUCE = '#d63212'


def _portion(dish, food):
    cooked_rice(food, (-5.75, 1.21, FLOOR))['body'] = 'Steamed rice'
    gravy = liquid(lathe('Black bean gravy', [(0, 0), (5.66, 0), (5.88, .18), (5.6, .38),
                                              (5.28, .54), (0, .54)], '#54242a', (4.11, 0, FLOOR), dish))
    gravy.scale.y = 1.51
    shoulder = cube(2, food, meat='#a14d29', fat='#e8a973')
    shoulder['body'] = shoulder.name
    shoulder.location = 3.25, .34, FLOOR
    for x, y in ((4.31, -5.42), (3.62, 5.94)):
        piece = sausage_slice(food)
        piece.location = x, y, FLOOR
        piece['body'] = piece.name
    rng = Random(231)
    pile = []
    for i in range(8):
        x = -.48+i*1.36
        for j in range(10):
            y = (j-4.5)*1.57
            if ((x-4.11)/5.63)**2+(y/8.46)**2 > 1:
                continue
            if -.09 < x < 6.46 and -3.08 < y < 3.68:
                continue
            if hypot(x-4.31, y+5.42) < 3.2 or hypot(x-3.62, y-5.94) < 3.2:
                continue
            pile.append((x, y, FLOOR, pi/2+rng.uniform(-.31, .31)))
    pulse = beans(food, pile)
    pulse['body'] = pulse.name
    for x in (2, 6):
        steam(food, x, 3.18, 1.2, 7+x/4, x)
    return shoulder


def plate_stew(view):
    dish = plate(glaze='#f9ebce')
    food = group('Stew and sides', parent=dish)
    food['inside'] = dish['wall']
    shoulder = _portion(dish, food)
    support = Surface.evaluated(shoulder.children[0], bpy.context.evaluated_depsgraph_get())
    for i in range(2):
        half = orange_bite(2-i, food)
        for f in range(1, 21+6*i):
            fall = ease(f, 1+i*6, 20+i*6)
            key(half, f, (-5.16+(2*i-1)*(.08+4*(1-fall)), -4.09, FLOOR+(WIDTH-.018)/2+26*(1-fall)),
                (pi/2, 0, (i-1)*pi/2))
    pour_tablespoon('Hot pepper sauce', SAUCE, (7.94, -.69, 10.83), lambda f: 1.42, 27, 44)
    pool = liquid(ball('Pepper sauce', (7.94, -3.04, 1.33), (1.25, 1.94, .24), SAUCE, dish))
    scale_at(pool, 32, (0,)*3)
    scale_at(pool, 51, (1,)*3)
    poses = feed_board(dish, 61, 79, travel=4.5, height=14.85, approach=49)
    for i in range(6):
        row, lane = divmod(i, 2)
        x, y = 1.45+row*1.65, (lane-.5)*2.12+.34
        angle = .39*sin(i)
        leaf = parsley(food, (x, y, 0), angle)
        shell = Surface.evaluated(leaf, bpy.context.evaluated_depsgraph_get())
        z = shell.drop(FLOOR, [support])
        slide(leaf, poses, 61+row*8+lane*2, 1.31+row*3.55, y, .084, 0,
              (x, y, z), angle, clearance=.93)
    cam = camera((2.8, 0, 4.65), 48, 49 if view == 'main' else 61, 7)
    home = cam.location.copy()
    for f in FRAMES:
        serve = ease(f, 89, 105)
        key(dish, f, (1.3*serve, -.8*serve, 0), (0, 0, -.18*serve))
        key(cam, f, (home.x-1.5*serve, home.y, home.z-1.34*serve))
        cam.data.ortho_scale = 48-7.8*serve
        cam.data.keyframe_insert('ortho_scale', frame=f)
