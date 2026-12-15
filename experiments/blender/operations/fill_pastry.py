"""Lift the skillet off its element, walk the low lip across the shell and empty it."""

from math import cos, hypot, sin, sqrt
from random import Random

from mathutils import Euler, Vector

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.phyllo import BASE
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.crostini import frame_camera
from operations.line_pastry import shell
from operations.preheat import skillet_hob
from operations.saute_roots import ANGLE, vegetables


def _spots():
    rng = Random(647)
    cells = []
    for i in range(-7, 8):
        for j in range(-7, 8):
            x, y = 1.24*i, 1.38*(j+.5*(i%2))
            cells.append((x+rng.uniform(-.13, .13), y+rng.uniform(-.15, .15)))
    return sorted(cells, key=lambda p: hypot(*p))


def _lift(view):
    pan = skillet()
    pan.location.x = -34
    skillet_hob(pan, Heat.MEDIUM)
    cam = camera((-17, 0, 3), 91)
    poses = {}
    for f in FRAMES:
        lift = ease(f, 2, 20)
        tilt = ease(f, 17, 39)-ease(f, 83, 102)
        reach = ease(f, 17, 36)
        retreat = ease(f, 82, 105)
        advance = max(0, min(1, (f-40)/40))
        edge = 5.62-16*advance
        pitch = 1.09*tilt
        angle = Euler((0, pitch, ANGLE*(1-lift)), 'XYZ')
        center = Vector((-34+(edge+34-17.45*cos(pitch)-4.5*sin(pitch))*reach-44*retreat,
                         0, 11.6*lift+17.45*sin(pitch)-4.5*cos(pitch)*reach))
        key(pan, f, center, angle)
        poses[f] = center, pitch
        detail = ease(f, 90, 105)
        target = (-17+12*reach+5*detail, 1.9, 3.6+6.6*lift*(1-detail)+10*tilt)
        frame_camera(cam, f, target, 98-5*reach-46*detail,
                     (40 if view == 'main' else 48)+3*tilt, 3+12*tilt)
    return poses


def _slide(cut, poses, start, end, release, height):
    spin = cut.rotation_euler.copy()
    for f in range(1, release+1):
        pos, a = poses[f]
        # Shallow bottom, then the curved 3.9 cm rise to the skillet rim.
        t = ease(f, release-29, release)
        y = start.y+(end.y-start.y)*t
        x = start.x+(sqrt(17.68**2-y*y)-start.x)*t
        r = hypot(x, y)
        rise = min(1, max(0, (r-14.36)/2.75))
        z = FLOOR+height+rise*4.11
        point = pos+Vector((x*cos(a)+z*sin(a), y, z*cos(a)-x*sin(a)))
        key(cut, f, point, (spin.x, a, spin.z))
    for dt in range(1, 10):
        t = dt/9
        p = point.lerp(end, t)
        p.z = point.z+(end.z-point.z)*(.25*t+.75*t*t)
        key(cut, release+dt, p, (spin.x, a*(1-t), spin.z))


def filling(pan, *, poses=None):
    cuts = vegetables()
    spots = sorted(_spots()[:len(cuts)], reverse=True)
    cuts.sort(key=lambda pair: -pair[0].location.x)
    for (cut, height), (x, y) in zip(cuts, spots, strict=True):
        start = cut.location.copy()
        dest = Vector((x, y, BASE+height))
        cut.parent = pan
        if poses:
            _slide(cut, poses, start, dest, round(60-2.5*x), height)
        else:
            cut.location = dest


def transfer(view):
    pan = shell()
    filling(pan, poses=_lift(view))
