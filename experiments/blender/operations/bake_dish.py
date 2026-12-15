"""Load a shallow dish onto the central rack or retrieve it through the open door."""

from math import pi, sin

from assets.appliances.oven import RACK, oven
from core.camera import camera
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from effects.steam import steam
from operations.crostini import frame_camera


def heat_curls(dish, height, *, start=1, end=106, strength=1):
    for i, x in enumerate((-4.3, -.75, 3.2)):
        vapor = steam(dish, x, 1.7+.9*sin(i), height, 7+sin(i), i)
        for f in FRAMES:
            w = strength*(ease(f, start, start+15) if start > 1 else 1)
            if end <= 105:
                w *= 1-ease(f, 1, end)
            scale_at(vapor, f, (w, w, w))


def bake(view, dish, *, retrieve=True, load=True, size=47):
    _, door = oven()
    cam = camera((0, -22, 12), size)
    for f in FRAMES:
        insert = ease(f, 8, 28) if load else 1
        close = ease(f, 29, 42) if load else 1
        start = 62 if load else 3
        reopen = ease(f, start, start+13) if retrieve else 0
        take = ease(f, start+14, start+33) if retrieve else 0
        travel = insert-take
        key(door, f, rot=(pi/2*(1-close+reopen), 0, 0))
        key(dish, f, (0, -22+40.5*travel, RACK+1.35*(1-travel)))
        wide = (ease(f, 3, 23) if load else 1)-(ease(f, start+19, start+41) if retrieve else 0)
        el = (45 if view == 'main' else 55)*(1-wide)+14*wide
        target = (0, -22*(1-wide), 14.5+3.1*wide-2.7*sin(pi*wide))
        frame_camera(cam, f, target, size+(89-size)*wide, el, 3)
