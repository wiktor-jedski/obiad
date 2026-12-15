"""Turn pepper cups around their centres and move a lined tray on the oven rack."""

from math import cos, pi, sin

from assets.appliances.oven import RACK, oven
from assets.cookware.parchment import PAPER, lined_sheet
from assets.cookware.platter import FLOOR, platter
from assets.ingredients.pepper_cups import RIM, cap, cup
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from operations.crostini import frame_camera

PITCH = 6.92
PLATE = 41
COUNTER = RACK+1.35
FRONT = -51


def _centre(i):
    return (i%4-2.5)*PITCH, 9.5*(i//4)


def _beside(i):
    if i < 4:
        return _centre(i)[0], -9.5
    return (1.5+i%2)*PITCH, 9.5*(i//2-2)


def reserved(i):
    slot = (4, 0, 5, 1, 2, 3, 6, 7)[i]
    return PLATE+(slot%4-1.5)*7.08, (slot//4-.5)*8.5, FLOOR


def upright(i):
    return (i%4-1.5)*7.05, (i//4-.5)*7.16, PAPER


def tops_plate(z=0, y=0):
    plate = platter('Pepper plate', (PLATE, y, z))
    plate.rotation_euler.z = pi/2
    return plate


def _turn(pivot, f, x, y, z, t):
    # The cup origin is the centre of its bottom, not its rotation centre.
    a = pi*t
    key(pivot, f, (x, y+RIM/2*sin(a), z+RIM/2*(1-cos(a))), (a, 0, 0))


def _load(tray, *, roasted, arranging=False, turning=False):
    lids = []
    for i in range(8):
        x, y = _centre(i)
        pivot = group('Turn about equator', parent=tray)
        cup(i, pivot, roasted=roasted).rotation_euler.z = pi/4
        if arranging and i%4 == 0:
            start = 2 if i else 23
            for f in range(start, start+35):
                t = ease(f, start, start+34)
                height = PAPER*t+6.8*sin(pi*t)
                _turn(pivot, f, x-13*(1-t), y, height, ease(f, start+4, start+29))
        elif turning:
            start = 4+(3-i%4)*11+(i//4)*6
            u, v, _ = upright(i)
            for f in FRAMES:
                t = ease(f, start, start+29)
                shift = ease(f, 74, 100)
                _turn(pivot, f, x+(u-x)*shift, y+(v-y)*shift, PAPER+5.6*sin(pi*t), 1-t)
        else:
            _turn(pivot, 1, x, y, PAPER, 1)
        if turning:
            continue
        x, y = _beside(i)
        lid = cap(i, tray, roasted=roasted)
        lids.append(lid)
        lid.rotation_euler.z = pi/4
        lid.location = (x, y, PAPER)
        if arranging and i < 2:
            start = 46 if i else 66
            for f in range(start, start+34):
                t = ease(f, start, start+33)
                key(lid, f, (x-19*(1-t), y, PAPER*t+5.3*sin(pi*t)))
    return lids


def arrange(view):
    tray = lined_sheet()
    _load(tray, roasted=False, arranging=True)
    cam = camera((0, 0, 0), 62)
    for f in FRAMES:
        t = ease(f, 69, 103)
        frame_camera(cam, f, (-9*(1-t), 0, 2.4), 71-15*t, 43 if view == 'main' else 59, -3)


def rack(cam, door, tray, view, f, travel, closed, wide):
    key(door, f, rot=(pi/2*(1-closed), 0, 0))
    key(tray, f, (0, FRONT+(18.5-FRONT)*travel, COUNTER-1.35*travel))
    el = (45 if view == 'main' else 56)*(1-wide)+11*wide
    frame_camera(cam, f, (0, FRONT*(1-wide), 15+4*wide), 59+39*wide, el, 3)


def bake(view):
    _, door = oven()
    tray = lined_sheet()
    _load(tray, roasted=False)
    cam = camera((0, 0, 0), 62)
    for f in FRAMES:
        rack(cam, door, tray, view, f, ease(f, 19, 62), ease(f, 64, 87), ease(f, 2, 27))


def transfer_tops(view):
    _, door = oven()
    tray = lined_sheet()
    lids = _load(tray, roasted=True)
    tops_plate(COUNTER, FRONT)
    # Two adjacent shoulders travel together; fill the far side of the plate first.
    for batch, pair in enumerate(((5, 7), (4, 6), (3, 2), (1, 0))):
        for i in pair:
            x, y = _beside(i)
            dx, dy, dz = reserved(i)
            start = 40+batch*14
            for f in range(start, start+22):
                lift = ease(f, start, start+5)-ease(f, start+16, start+21)
                t = ease(f, start+4, start+17)
                # Separate into two rows before converging at the column centre.
                lane = ease(f, start+3, start+9) if batch >= 2 else t
                key(lids[i], f, (x+(dx-x)*t, y+(dy-y)*lane, PAPER+(dz-PAPER)*t+7.9*lift))
    cam = camera((0, 0, 0), 62)
    for f in FRAMES:
        detail = ease(f, 22, 43)
        key(door, f, rot=(pi/2*ease(f, 1, 14), 0, 0))
        travel = ease(f, 15, 38)
        key(tray, f, (0, 18.5+(FRONT-18.5)*travel, RACK+1.35*travel))
        el = 11+(36 if view == 'main' else 48)*detail
        frame_camera(cam, f, (18*detail, FRONT*detail, 19-4*detail), 98-10*detail, el, 3)


def turn_upright(view):
    tray = lined_sheet()
    _load(tray, roasted=True, turning=True)
    camera((0, 0, 3.9), 56, 42 if view == 'main' else 59)
