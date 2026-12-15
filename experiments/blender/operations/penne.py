"""Salt and boil short tubes; drain in the boiler's lift-out colander."""

from math import cos, pi, sin

from assets.cookware.pasta_pot import GRID
from assets.ingredients.penne import GOLD, RADIUS, penne
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from core.primitives import group
from operations.crostini import frame_camera
from operations.seasoning import shake
from operations.slide import slide
from operations.spaghetti import COOKED, WATER, kettle, lift
from operations.stir_fry import feed_board


def basket_spots():
    for layer in range(3):
        turn = .87*layer
        row = []
        for j in range(-4, 5):
            count = (4, 4, 4, 3, 2)[abs(j)]
            for k in range(count):
                x, y = (k-(count-1)/2)*4.37, j*2.15
                row.append((x*cos(turn)-y*sin(turn), y*cos(turn)+x*sin(turn)))
        row.sort()
        for i in range(0, len(row), 8):
            for x, y in sorted(row[i:i+8], key=lambda p: p[1]):
                yield x, y, RADIUS*(1+2*layer), turn+.24*sin(x+y)


def cook_tubes(view):
    pot, _, _ = kettle(lambda f: WATER+(COOKED-WATER)*ease(f, 45, 80))
    seasoning = group('Salt over boiler')
    seasoning['wall'] = pot['wall']
    seasoning.rotation_euler.z = pi
    shake(seasoning, [], pepper=False, level=WATER, first=14, duration=12)
    poses = feed_board(pot, 43, 69, approach=28, height=13.6, travel=8)
    food = group('Cooking pasta')
    food['role'] = 'soft'
    gold = tint(GOLD, [(47, '#ef9d22'), (96, GOLD)])
    for i, (x, y, z, angle) in enumerate(basket_spots()):
        tube = penne(food, color=gold)
        shelf, index = divmod(i, 32)
        row, lane = divmod(index, 8)
        release = 42+7*row+2*shelf+lane%2
        slide(tube, poses, release, 1.86+3.62*row, (lane-3.5)*1.31, z, 0,
              (x, y, WATER-.77), angle, clearance=1.94)
        for f in range(release+10, 106):
            t = ease(f, release+10, 104)
            a = .73*t
            h = WATER-.77+(GRID+z-WATER+.77)*t+.34*sin(f*.44+i)*(1-t)*t
            key(tube, f, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), h), (0, 0, angle+a))
    cam = camera((0, 0, 4), 57)
    for f in range(1, 106):
        wide = ease(f, 22, 38)-ease(f, 79, 97)
        frame_camera(cam, f, (2+4*wide, 0, 3+4*wide), 48+16*wide, 65 if view == 'main' else 76, 5)


def drain_tubes(view):
    _, basket, _ = kettle(lambda f: COOKED-1.6*ease(f, 35, 67), stop=30)
    bed = group('Drained tubes', parent=basket)
    bed.rotation_euler.z = .73
    for x, y, z, angle in basket_spots():
        tube = penne(bed)
        tube.location = (x, y, z)
        tube.rotation_euler.z = angle
    track = lift(basket, 7, 93)
    cam = camera((0, 0, 7), 62)
    for f in track:
        t = ease(f, 22, 89)
        frame_camera(cam, f, (0, 0, 3.2+9.3*t), 52+23*t, (76 if view == 'high' else 64)-30*t, -7)
