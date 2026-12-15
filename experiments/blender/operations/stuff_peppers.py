"""Finish the last pepper from the pan, distribute cheese and return the saved caps."""

from math import cos, pi, sin

from assets.appliances.oven import oven
from assets.cookware.parchment import PAPER, lined_sheet
from assets.cookware.plate import FLOOR, plate
from assets.cookware.skillet import skillet
from assets.ingredients.pepper_cups import RIM, cap, cup
from assets.ingredients.stuffing import mozzarella, portion, stuffing
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.timing import FRAMES
from effects.steam import steam
from operations.crostini import frame_camera
from operations.roast_peppers import COUNTER, FRONT, rack, reserved, tops_plate, upright


def _tray(*, filling=False, cheese=False, sprinkle=False, melt=False):
    tray = lined_sheet()
    peppers = []
    for i in range(8):
        fruit = cup(i, tray, roasted=True)
        fruit.rotation_euler.z = pi/4
        fruit.location = upright(i)
        filling_bed = stuffing(fruit, i, unfinished=filling and i == 3)
        if cheese:
            mozzarella(fruit, i, sprinkle=sprinkle, melt=melt)
        if not melt and i in (0, 3, 5):
            steam(filling_bed, 0, 0, RIM+.42, 4.12, i)
        peppers.append(fruit)
    return tray, peppers


def spoon_in(view):
    _tray(filling=True)
    pan = skillet()
    pan.location.x = 41.5
    pan.rotation_euler.z = -.63
    spoon = tablespoon()
    x, y, _ = upright(3)
    # The last two spoonfuls wait side by side near the lower lip of the pan.
    for j in range(2):
        start = 1+51*j
        course = -6.2+5.25*j
        load = portion(None, j)
        steam(load, 0, 0, 1.1, 3.65, j)
        for dt in range(51):
            f = dt+start
            dip = ease(dt, 0, 8)
            scoop = ease(dt, 5, 12)
            lift = ease(dt, 11, 20)
            transfer = ease(dt, 16, 29)
            roll = ease(dt, 27, 35)-ease(dt, 40, 46)
            withdraw = ease(dt, 42, 50)
            dest = 39 if not j else 14
            sx = 39-5.8*scoop-21.8*transfer+(dest-11.4)*withdraw
            sy = course+(y-course)*transfer+(-.95-y if not j else 0)*withdraw
            sz = 7.6-5.31*dip+9.31*lift-1.6*transfer+(-2.4 if not j else 1.8)*withdraw
            tilt = -.4*dip+.31*scoop-1.86*roll+.09*withdraw
            key(spoon, f, (sx, sy, sz), (0, tilt, 0))
            if dt < 11:
                key(load, f, (33.2, course, 1.63+.66*scoop), (0, -.09*scoop, 0))
            elif dt <= 33:
                key(load, f, (sx, sy, sz), (0, tilt, 0))
            elif dt <= 42:
                t = (dt-33)/9
                drop = 5.94-1.4*j
                key(load, f, (11.4+(x-11.4)*t, y, 10-drop*(.25*t+.75*t*t)), (0, -1.65-1.46*t, 0))
                scale_at(load, f, (1, 1, 1-ease(dt, 38, 42)))
        hidden_at(load, start+41, False)
        hidden_at(load, start+42, True)
    cam = camera((0, 0, 0), 67)
    for f in FRAMES:
        t = ease(f, 80, 105)
        key(pan, f, (41.5+24*ease(f, 80, 98), 0, 0))
        frame_camera(cam, f, (23-19*t, -1, 5), 84-25*t, 42 if view == 'main' else 56, 6)


def scatter(view):
    _tray(cheese=True, sprinkle=True)
    camera((0, 0, 5.5), 51, 45 if view == 'main' else 57, -3)


def cover(view):
    _tray(cheese=True)
    tops_plate()
    for i in range(8):
        lid = cap(i, roasted=True)
        x, y, z = reserved(i)
        dx, dy, _ = upright(i)
        start = 1+i*11
        for f in range(start, start+27):
            rise = ease(f, start, start+7)
            move = ease(f, start+6, start+20)
            lower = ease(f, start+20, start+26)
            key(lid, f, (x+(dx-x)*move, y+(dy-y)*move, z+(13-z)*rise-(13-RIM-PAPER)*lower),
                (0, 0, pi/4))
    cam = camera((0, 0, 0), 84)
    for f in FRAMES:
        t = ease(f, 88, 105)
        frame_camera(cam, f, (19*(1-t), 0, 6), 85-29*t, 39 if view == 'main' else 56)


def finish(view):
    _, door = oven()
    tray, peppers = _tray(cheese=True, melt=True)
    serving = plate(38, FRONT)
    key(serving, 57, (86, FRONT, COUNTER))
    key(serving, 73, (38, FRONT, COUNTER))
    cam = camera((0, 0, 0), 74)
    for i, fruit in enumerate(peppers):
        lid = cap(i, fruit, roasted=True)
        lid.location.z = RIM
        if i != 3:
            continue
        x, y, _ = upright(i)
        vapor = steam(fruit, 0, 0, RIM, 5.33, 1.8)
        scale_at(vapor, 91, (0,)*3)
        scale_at(vapor, 101, (1,)*3)
        for f in range(72, 106):
            move = ease(f, 74, 88)
            lift = sin(pi*ease(f, 72, 90))
            key(fruit, f, (x+(34-x)*move, y*(1-move), PAPER+(FLOOR-PAPER)*move+4.8*lift))
            reveal = ease(f, 90, 101)
            land = ease(f, 99, 105)
            dx = 9*reveal
            key(lid, f, (dx*cos(pi/4), -dx*sin(pi/4), RIM*(1-land)+3*sin(pi*ease(f, 88, 104))))
    for f in FRAMES:
        travel = ease(f, 9, 29)-ease(f, 52, 72)
        closed = ease(f, 30, 39)-ease(f, 42, 51)
        if f < 52:
            rack(cam, door, tray, view, f, travel, closed, ease(f, 1, 13))
        else:
            rack(cam, door, tray, view, f, travel, closed, 1)
            near = ease(f, 53, 74)
            plated = ease(f, 75, 96)
            frame_camera(cam, f, (18*near+19*plated, FRONT*near, 19-4*near), 98-10*near-44*plated,
                         11+(33 if view == 'main' else 42)*near, 3)
