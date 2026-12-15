"""Carry two courses of potato rounds from the plate, seasoning between courses."""

from math import sin

from mathutils import Euler, Vector

from assets.cookware.gratin_dish import FLOOR, gratin_dish
from assets.cookware.plate import FLOOR as PLATE_FLOOR
from assets.cookware.plate import plate
from assets.ingredients.gratin import COLUMNS, LAYERS, PITCH, layers
from assets.ingredients.seasoning import salt_crystal
from assets.utensils.shaker import shaker
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.timing import FRAMES
from operations.crostini import frame_camera


def _season(starts):
    jar, holes = shaker(pepper=False)
    poses = {}
    for f in FRAMES:
        start = starts[int(f > starts[0]+23)]
        reach = ease(f, start-9, start)-ease(f, start+12, start+21)
        wave = sin((f-start)*1.4)*reach
        x = 13.42-reach*(8.02+10.8*ease(f, start, start+12))
        angle = Euler((.14*reach, -2.91*reach+.07*wave, 0))
        pos = Vector((x, .4, 15.5-4.1*reach+.28*wave))
        key(jar, f, pos, angle)
        poses[f] = pos, angle.to_matrix()
    for j, start in enumerate(starts):
        for i, (x, y) in enumerate(reversed(COLUMNS)):
            f = start+i
            pos, rot = poses[f]
            for k, hole in ((-1, 4), (1, 1)):
                point = pos+rot @ (holes[hole]+Vector((0, 0, .51)))
                grain = salt_crystal(None, point, i)
                grain['role'] = 'particle'
                hidden_at(grain, f-1, True)
                hidden_at(grain, f, False)
                z = FLOOR+PITCH*(LAYERS-1+j)
                target = Vector((x+.4*sin(i), y+.91*k, z+.32))
                for dt in range(7):
                    t = dt/6
                    p = point.lerp(target, t)
                    p.z += (point.z-target.z)*t*(1-t)*.29
                    key(grain, f+dt, p)
                # Moist starch takes up the seasoning before the next course.
                for dt, size in ((6, 1), (7, 1), (12, 0)):
                    scale_at(grain, f+dt, (size,)*3)
                    key(grain, f+dt, (target.x, target.y, z+.32*size))


def layer_potatoes(view):
    dish = gratin_dish()
    source = -29
    plate(source)
    for layer, i, disc in layers(dish):
        if layer < LAYERS-2:
            continue
        j = layer-(LAYERS-2)
        first = 2+46*j+(3-i//3)*4+i%3
        x, y, z = disc.location
        low = PLATE_FLOOR+PITCH*(1.5-j)
        for f in range(first, first+22):
            lift = ease(f, first, first+5)
            across = ease(f, first+4, first+16)
            land = ease(f, first+16, first+21)
            key(disc, f, (x+source*(1-across), y, low+(8.3-low)*lift-(8.3-z)*land))
    _season((33, 79))
    cam = camera((-12.4, 0, 4), 66)
    for f in FRAMES:
        # Keep both vessels in frame during the transfers. Close in to make
        # individual grains visible while the shaker is over each course.
        close = ease(f, 24, 34)-ease(f, 44, 54)+ease(f, 70, 80)
        frame_camera(cam, f, (-12.4+14*close, 0, 4+2*close), 66-24*close,
                     45 if view == 'main' else 58)
