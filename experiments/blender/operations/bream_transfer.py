"""Lift gently with opposing paddles around the broadest part of a bream."""

from math import pi

from assets.cookware.board import board
from assets.cookware.parchment import PAPER, lined_sheet
from assets.cookware.platter import FLOOR, platter
from assets.ingredients.baby_spinach import leaf
from assets.ingredients.fries import fries
from assets.utensils.grill_tongs import grill_tongs
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from effects.steam import steam
from operations.bream_prep import LANES
from operations.bream_roast import dressed
from operations.bream_seasoning import seasoned
from operations.crostini import frame_camera


def _lift(fish, source, target, tool, jaws, first, period):
    # The pad extends 1.325 along its arm. At .031 rad its leading corner
    # is 5.1*cos(a)-19.325*sin(a) = 4.498 from the centre of the fish.
    for f in FRAMES:
        t = (f-first)/period
        travel = ease(t, .28, .71)
        high = ease(t, .19, .34)-ease(t, .65, .8)
        x, y, z = (u+(v-u)*travel for u, v in zip(source, target))
        z += 6.7*high
        key(fish, f, (x, y, z))
        if not 0 <= t <= 1:
            continue
        grip = ease(t, .11, .19)-ease(t, .8, .88)
        reach = 1-ease(t, 0, .11)+ease(t, .88, 1)
        key(tool, f, (x-3.85, y, z+2.2+5.9*reach), (-pi/2, 0, pi/2))
        for sign, jaw in zip((-1, 1), jaws):
            key(jaw, f, rot=(0, 0, sign*(.046*grip-.015)))


def arrange(view):
    board().location.x = -43
    lined_sheet()
    tool, _, jaws = grill_tongs('fish')
    for i, y in enumerate(LANES):
        fish = seasoned(i)
        _lift(fish, (-47, y, 0), (0, y, PAPER), tool, jaws, 1+54*i, 44)
    cam = camera((0, 0, 0), 96)
    for f in FRAMES:
        t = ease(f, 86, 105)
        frame_camera(cam, f, (-21*(1-t), 0, 7-t*3), 95-38*t, 48 if view == 'main' else 64, 0)
        if f > 99:
            key(tool, f, (-3.85-34*ease(f, 99, 105), LANES[1], 8.445))


def serve(view):
    tray = lined_sheet()
    dressed(0, tray, state='baked')
    fish = dressed(1, tray, state='baked')
    plate = platter('Fish plate', (42, 0, 0))
    plate.rotation_euler.z = pi/2
    fries(plate, (5.81, -6.19, FLOOR)).rotation_euler.z = -pi/2
    salad = group('Green salad', (5.76, 6, FLOOR), plate)
    for i, (x, y, a) in enumerate(((-2.04, -.8, -.49), (2, .4, .41), (0, -2.01, 1.95),
                                   (-.5, 1.78, -.57), (.84, -.32, 1.6), (-.72, .12, -1.32))):
        leaf(salad, (x, y, i*.16), i).rotation_euler.z = a
    tool, _, jaws = grill_tongs('fish')
    _lift(fish, (0, LANES[1], PAPER), (42, -5.41, FLOOR), tool, jaws, 4, 76)
    for i in range(3):
        steam(fish, -5+i*4.04, .1, 4.19, 4.62, i*1.41)
    cam = camera((0, 0, 0), 90)
    for f in FRAMES:
        t = ease(f, 55, 102)
        frame_camera(cam, f, (19.5+22.5*t, 0, 5-3*t), 90-44*t, 49 if view == 'main' else 64, 0)
    key(tool, 96, (38.15, -5.41, 40))
