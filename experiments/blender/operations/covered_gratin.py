"""Bake under the stoneware dome, vent outside the oven and brown uncovered."""

from math import pi, sin

from assets.appliances.oven import RACK, oven
from assets.cookware.gratin_dish import RIM
from assets.cookware.gratin_lid import gratin_lid
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.bake_dish import bake, heat_curls
from operations.crostini import frame_camera
from operations.gratin_topping import topped_gratin


def covered(view):
    dish = topped_gratin(uncovered=False)
    lid = gratin_lid(dish)
    key(lid, 1, (-4.2, 0, RIM+5.68))
    key(lid, 6, (0, 0, RIM+3.45))
    key(lid, 10, (0, 0, RIM))
    bake(view, dish, retrieve=False, size=52)


def finish(view):
    _, door = oven()
    dish = topped_gratin(uncovered=True)
    lid = gratin_lid(dish)
    heat_curls(dish, 3.19, start=30, end=50)
    heat_curls(dish, 3.19, start=85)
    cam = camera((0, 0, 17.6), 89)
    for f in FRAMES:
        open_door = ease(f, 2, 13)-ease(f, 58, 68)+ease(f, 76, 86)
        pull = ease(f, 14, 27)-ease(f, 44, 57)+ease(f, 87, 100)
        key(door, f, rot=(pi/2*open_door, 0, 0))
        key(dish, f, (0, 18.5-40.5*pull, RACK+1.35*pull))
        lift = ease(f, 28, 36)
        off = ease(f, 34, 46)
        key(lid, f, (-56*off, 0, RIM+7.13*lift+2*off))
        close = ease(f, 15, 29)-ease(f, 43, 55)+ease(f, 87, 103)
        detail = ease(f, 91, 105)
        height = 17.6-1.42*close-2.7*sin(pi*close)-1.21*detail
        angle = 14+(33 if view == 'main' else 41)*close+6*detail
        frame_camera(cam, f, (0, -22*close, height), 89-37*close-12*detail, angle, 3)
