"""Rinse two apples, blot the skins, fan out both sets of eighths and pare the cores."""

from math import cos, pi, sin, sqrt

import numpy as np

from assets.cookware.board import board
from assets.ingredients.apple import CORE, RADIUS, apple_wedge, blush, seed_case, whole
from assets.utensils.knife import EDGE_HALF_WIDTH, knife
from assets.utensils.tea_towel import U, V, tea_towel
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.liquids import liquid
from operations.crostini import frame_camera
from operations.wash_produce import rinse_row


def wash_apples(view):
    def travel(f):
        return 9.2*ease(f, 12, 41)

    def jet_height(f):
        r = min(travel(f), 9.2-travel(f))
        return RADIUS+sqrt(RADIUS**2-r*r) if r < RADIUS else .02

    rinse_row(3, 49, jet_height)
    for i in range(2):
        apple = whole()
        for f in FRAMES:
            y = .36+travel(f)-9.2*i
            roll = .71*sin(.2*f)*(1-ease(f, 67, 82))
            key(apple, f, (24*ease(f, 51, 72), y, RADIUS), (roll, 0, 0))
        for j in range(10):
            x, a = 1.99*sin(3.54*j), .84*cos(2.4*j)
            r = RADIUS-.06*x*x
            drop = liquid(ball('Water pearl', (x, r*sin(a), r*cos(a)), (.17, .2, .22), '#99e4ff', apple))
            for f, size in ((6+28*i+j, 0), (12+28*i+j, 1), (76, 1), (81, 0)):
                scale_at(drop, f, (size,)*3)
    fabric = tea_towel(np.dstack((5.1*U, 9.3*V, -.046*(5.1*U)**2-.31*(1+np.cos(6.36*V)))))
    fabric['role'] = 'soft'
    for f in FRAMES:
        lift = 1-ease(f, 72, 81)+.27*sin((f-81)*.26)**2+ease(f, 91, 98)
        key(fabric, f, (24+36*(1-ease(f, 55, 74)+ease(f, 95, 105)), 4.96+.38*sin(f*.27), 7.01+4*lift))
    cam = camera((0, 0, 0), 42)
    for f in FRAMES:
        t = ease(f, 51, 72)
        frame_camera(cam, f, (24*t, -4.24+travel(f), 6), 49-9*t, 39 if view == 'main' else 54, 14)


def _segment(half, skin, index, last_hit):
    side = 1 if index < 2 else -1
    outer = index in (0, 3)
    axis = group('Radial cut', parent=half)
    face = group('Cut face', parent=axis)
    face.rotation_euler.z = 0 if side > 0 else pi
    fruit = apple_wedge(face, skin=skin)
    core = seed_case(face)
    for part in (*fruit.children, *core.children):
        hidden_at(part, 8, True)
        hidden_at(part, 9, False)
    # The outer eighths already have a cut face on the maple. Separate
    # those first, then tip the two middle segments onto the same plane.
    for f in range(last_hit, 72):
        move = ease(f, 60 if outer else 63, 70)
        tilt = 0 if outer else side*pi/4*(1-ease(f, 64, 71))
        key(axis, f, (0, side*(5.38 if outer else .8)*move, 0), (tilt, 0, 0))
    trim = 76+7*(3-index)
    key(core, trim+2, (0, 0, 0))
    key(core, trim+6, (0, -.4, 0))
    key(fruit, trim+2, (0, 0, 0))
    key(fruit, trim+6, (0, .59, 0))


def cut_apples(view):
    board()
    tool = knife()
    skin = blush()
    for x in (-4.2, 3.1):
        apple = whole()
        apple.location = (x, 0, RADIUS)
        for part in apple.children:
            hidden_at(part, 8, False)
            hidden_at(part, 9, True)
        for side in (-1, 1):
            half = group('Apple half')
            for f in range(9, 62):
                angle = -side*pi/2*(1-ease(f, 9, 20))
                y = 5*side*cos(angle)*(1-ease(f, 57, 61))
                key(half, f, (x+side*8.15*ease(f, 52, 57), y, RADIUS*abs(sin(angle))), (angle, 0, 0))
            for i in range(4):
                _segment(half, skin, i, 33 if side < 0 else 51)
    key(tool, 1, (-2.32, 0, 8.31), (0, 0, 0))
    key(tool, 9, (-.17, 0, .012), (0, 0, 0))
    key(tool, 14, (-.17, 0, 8.31), (0, 0, 0))
    for side in (-1, 1):
        for i, tilt in enumerate((pi/4, 0, -pi/4)):
            hit = 23+5*i+18*(side > 0)
            z = EDGE_HALF_WIDTH*abs(sin(tilt))+.014
            for dt, rise, offset in ((-2, 4.65, -3.1), (0, 0, -.65), (2, 4.65, -.41)):
                key(tool, hit+dt, (offset, 5*side-rise*sin(tilt), z+rise*cos(tilt)), (tilt, 0, 0))
    key(tool, 58, (-6, -6.4, 6), (0, 0, 0))
    for row in range(4):
        hit = 76+7*row
        y = (-1 if row < 2 else 1)*(CORE+(5.38 if row in (0, 3) else .8))
        key(tool, hit-3, (-12, y, 4.26))
        key(tool, hit-1, (-10.58, y, .012))
        key(tool, hit+2, (9.63, y, .012))
        key(tool, hit+3, (10, y, 4.26))
    key(tool, 105, (1, 9, 5.3))
    cam = camera((0, 0, 0), 46)
    for f in FRAMES:
        widen = ease(f, 53, 70)
        frame_camera(cam, f, (3*widen, 0, 2.92), 47+13*widen, 55 if view == 'main' else 68, 2)
