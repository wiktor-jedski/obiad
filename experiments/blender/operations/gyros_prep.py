"""Trim poultry and draw into strips, rinse peeled carrots and cut short sticks."""

from math import cos, pi, sin

import bpy

from assets.cookware.board import board
from assets.fixtures.faucet import faucet
from assets.ingredients.aromatic_cuts import STICK_WIDTH, matchstick
from assets.ingredients.curry_chicken import tendon
from assets.ingredients.dicing_grid import dice
from assets.ingredients.peels import CARROT
from assets.utensils.knife import knife
from core.camera import camera
from core.materials import finish, mat, translucent
from core.motion import ease, key
from core.palette import WATER
from core.primitives import group
from effects.leaf_water import runoff
from effects.rinse_water import tap_jet
from operations.cut import draw, station
from operations.pat_dry import pat_dry
from operations.peel import peel_roots


def strips(view):
    tool = station()
    for name, color in [('Maple', '#e0eeee'), ('End grain', '#9e353b'), ('Juice groove', '#c05858')]:
        bpy.data.objects[name].active_material = mat(color)
    width = 1.5
    lanes = (-4.2, 3.92)
    seam = lanes[0]-2*width-.19
    trim = tendon()
    key(trim, 13, (-1.6, seam, 0))
    key(trim, 25, (-1.6, -9.75, 0))
    key(trim, 37, (10.4, -9.75, 0))
    cuts = [(13, seam, 14)]
    cuts += [(30+8*(3*n+c), y+(c-1)*width, 8) for n, y in enumerate(lanes) for c in range(3)]
    cuts.append((94, 0, 12))
    draw(tool, cuts, 4.65)
    pair = group('Turn sliced breasts')
    for f in range(74, 88):
        key(pair, f, (-1.6, 0, 0), (0, 0, pi/2*ease(f, 74, 87)))
    for n, lane in enumerate(lanes):
        for col in range(4):
            hit = cuts[1+3*n+min(col, 2)][0]
            for row in range(8):
                piece = dice(pair, row, col, 8, 4, width, chicken=True)
                x, y = (row-3.5)*width, lane+(col-1.5)*width
                key(piece, hit, (x, y, 0))
                y -= .18*(3-col)
                key(piece, hit+5, (x, y, 0))
                key(piece, 94, (x, y, 0))
                key(piece, 104, (x+(-2.2 if row < 4 else .61), y+(col-1.5)*.51+.65*(2*n-1), 0))


def peel_carrots(view):
    peel_roots(view, row=((CARROT, -2.64), (CARROT, 2.64)))
    bpy.data.objects['Board'].name = 'Peeling board'


def rinse_carrots(view):
    _, lever = faucet(finish('Mixer', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (6, .99), (87, .99), (95, .31)):
        key(lever, f, rot=(0, angle, 0))
    for i in range(2):
        root = CARROT.peeled(0, 0)
        path = {}
        for f in range(1, 106):
            x = 5.3*(i-ease(f, 46, 56))
            y = 3.9*cos(pi*(f-6)/42)
            key(root, f, (x, y, -2))
            path[f] = (x, y-4.9, -1.7)
        runoff(path, 10+43*i, 49+43*i)
    tap_jet(translucent('Water', WATER, .79),
            lambda f: .95-.73*cos(pi*(f-6)/42) if f not in range(50, 53) else -8, 1, 93)
    camera((0, -1, 2), 32, 39 if view == 'main' else 54)


def dry_carrots(view):
    board().name = 'Blotting board'
    for x in (-2.21, 2.21):
        CARROT.peeled(x, 0)
    towel = pat_dry((0, 0, 3.9), width=10, length=7, water=True)
    key(towel, 1, (12, 4, 9))
    camera((0, 0, 2), 32, 44 if view == 'main' else 63)


def sticks(view):
    board()
    tool = knife()
    camera((0, 0, 2.5), 46, 43 if view == 'main' else 57, 8)
    strikes = [(11+8*i, (i+1)*STICK_WIDTH, 8) for i in range(10)]
    draw(tool, strikes, 3.35)
    for lane, x in enumerate((-6.88, -3.2, .48, 4.16)):
        for i in range(11):
            y = STICK_WIDTH*(i+.5)
            piece = group('Carrot plank', (x, y, 0))
            length = 3.34-.72*((i-5)/5)**2+.09*cos(i*.54+lane)
            for tier in range(3):
                stick = matchstick(piece, length, carrot=True, material='#ff9929' if tier == 1 else None)
                stick.location.z += .31*tier
            hit = strikes[min(i, 9)][0]
            key(piece, hit, (x, y, 0), (0, 0, 0))
            n = 10-i
            dx = (lane-1.5)*.31*n+.16*sin(i*.88)
            key(piece, hit+7, (x+dx, y-.8*n, 0), (0, 0, .12*sin(1.38*i+lane)))
