"""Discard damaged Savoy wrappers, fry the shred and wilt it gently under glass."""

from math import cos, pi, sin, sqrt

import bpy
from mathutils import Matrix, Vector

from assets.appliances.hob import Heat
from assets.cookware.board import board
from assets.cookware.glass_lid import SKILLET_SEAT, skillet_lid
from assets.cookware.salad_bowl import RIM, bowl
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.fresh_cabbage import SAVOY, WILTED, bundle, shredded, wrapper
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.frying import sizzle
from effects.steam import steam
from operations.butter import butter_film
from operations.crostini import frame_camera
from operations.melt import melt_butter
from operations.peel import _release
from operations.preheat import skillet_hob
from operations.seasoning import shake
from operations.stir_fry import sweep

TURN = 3.74


def clean(view):
    board()
    root = group('Savoy cabbage', (0, 1, 0))
    ball('Cabbage heart', (0, 0, 6), (6.14, 6.14, 6), '#bcd565', root)
    for i in range(8):
        wrapper(root, i)
    for i in range(2):
        leaf, uv, position = wrapper(root, i, damaged=True)
        _release(leaf, uv, 4+i*43, 48, position)
    camera((0, -.54, 4.12), 43, 42 if view == 'main' else 59, 2)


def _station(heat):
    pan = skillet()
    pan.rotation_euler.z = 1.21
    skillet_hob(pan, heat)
    return pan


def _view(view, *, dial=False):
    camera((-1 if dial else -5, 1, 5), 66 if dial else 57, 48 if view == 'main' else 61, 4)


def melt(view):
    pan = _station(Heat.TO_MEDIUM)
    melt_butter(pan, FLOOR, 14.37, 16, 95, tbsp=3)
    sizzle(pan, 65, 106, FLOOR+.13)
    _view(view, dial=True)


def _position(i, move=1):
    r = 9.83 if i < 13 else 5.86 if i < 21 else 2.19
    a = 2*pi*(i/13 if i < 13 else (i-13)/8 if i < 21 else (i-21)/3)
    a += .47*sin(i*.27)+TURN*move*(.48 if i < 13 else 1)
    return (r*cos(a), r*sin(a), FLOOR+.035), a+pi/2


def tip_greens(vessel, radius, height, pieces, targets, *, start, end, lip, source, handle=0):
    """Sweep limp ribbons along the floor, up the curved wall and over the low lip."""
    poses = {}
    for f in FRAMES:
        reach = ease(f, 1, start)-ease(f, end+4, end+18)
        tilt = 1.41*ease(f, 6, end-2)*(1-ease(f, end+4, end+18))
        rot = Matrix.Rotation(-tilt, 3, 'Y')
        loc = Vector(source).lerp(Vector(lip)-rot @ Vector((-radius, 0, height)), reach)
        loc.z += 5.4*sin(pi*reach)
        loc.x += 36*ease(f, end+14, end+28)
        key(vessel, f, loc, (0, -tilt, handle))
        poses[f] = loc, rot, tilt
    pieces.sort(key=lambda p: p.location.x)
    for i, (piece, (xyz, yaw)) in enumerate(zip(pieces, targets, strict=True)):
        initial = piece.location.copy()
        angle = piece.rotation_euler.z
        lane = initial.y*.62
        release = start+round((end-start)*i/23)
        for f in range(1, release+1):
            loc, rot, tilt = poses[f]
            advance = ease(f, start-7, release-5)
            climb = ease(f, release-7, release-1)
            cross = ease(f, release-4, release)
            x = -sqrt(radius**2-lane**2)+4.2-5.22*cross
            pos = initial.lerp(Vector((x, lane, initial.z)), advance)
            pos.z += climb*(height+.46-initial.z)
            release_pos = loc+rot @ pos
            # The shreds stay with the accelerating bowl before leaving its lip.
            key(piece, f, release_pos, (0, -tilt, angle))
        for dt in range(1, 10):
            t = dt/9
            pos = release_pos.lerp(Vector(xyz), t)
            pos.z = release_pos.z+(xyz[2]-release_pos.z)*(.24*t+.76*t*t)
            turn = (yaw-angle+pi)%(2*pi)-pi
            key(piece, release+dt, pos, (0, -tilt*(1-t), angle+t*turn))


def fry(view):
    pan = _station(Heat.MEDIUM)
    butter_film(pan)
    vessel = bowl().parent
    pieces = shredded(None)
    targets = sorted((_position(i, 0), i) for i in range(24))
    tip_greens(vessel, 12.23, RIM, pieces, [pos for pos, _ in targets], start=22, end=50,
               lip=(4, 0, 12.1), source=(28, 0, 6.4))
    for piece, (initial, i) in zip(pieces, targets, strict=True):
        offset = piece.rotation_euler.z-initial[1]
        for f in range(61, 100):
            xyz, yaw = _position(i, ease(f, 62, 98))
            key(piece, f, xyz, (0, 0, yaw+offset))
    approach = group('Bring in turner')
    key(approach, 41, (0, 0, 12))
    key(approach, 50, (0, 0, 0))
    sweep(approach, 62, 98, TURN, depth=.71)
    sizzle(pan, 30, 106, FLOOR+.11)
    cam = camera((0, 0, 0), 69)
    for f in FRAMES:
        closer = ease(f, 51, 77)
        frame_camera(cam, f, (5-10*closer, 1, 11-6*closer), 78-18*closer,
                     42 if view == 'main' else 57, 5)


def _bed(*, cooking=False):
    colors = [tint(a, [(25, a), (75, b)]) for a, b in zip(SAVOY, WILTED, strict=True)] if cooking else []
    for i in range(24):
        piece = bundle(i, cooked=not cooking)
        piece.location, piece.rotation_euler.z = _position(i)
        if cooking:
            for k, color in enumerate(colors):
                piece.data.materials[k] = color
            piece.shape_key_add(name='Crisp')
            soft = piece.shape_key_add(name='Tender')
            for point in soft.data:
                point.co.z *= .64
            for f, amount in ((25, 0), (78, 1)):
                soft.value = amount
                soft.keyframe_insert('value', frame=f)


def cover(view):
    pan = _station(Heat.TO_LOW)
    butter_film(pan)
    _bed(cooking=True)
    lid = skillet_lid()
    for f in FRAMES:
        outside = 1-ease(f, 1, 19)+ease(f, 87, 105)
        up = 1-ease(f, 13, 30)+ease(f, 76, 93)
        key(lid, f, (38*outside, 0, SKILLET_SEAT+8.81*up))
    steam(lid, -8.22, 5.95, 1.97, 8.3, .46)
    for x in (-5.85, .42, 6.17):
        vapor = steam(None, x, 4.64, 1, 8.8, x)
        scale_at(vapor, 76, (0,)*3)
        scale_at(vapor, 99, (1,)*3)
    _view(view, dial=True)


def season(view):
    pan = _station(Heat.LOW)
    butter_film(pan)
    _bed()
    toppings = group('Cabbage seasoning')
    toppings['wall'] = pan['wall']
    graph = bpy.context.evaluated_depsgraph_get()

    def landing(x, y):
        _, hit, *_ = bpy.context.scene.ray_cast(graph, (x, y, 4), (0, 0, -1))
        return hit.z+.21

    occupied = []
    for pepper in (False, True):
        shake(toppings, occupied, pepper=pepper, level=1.27, surface=landing)
    camera((-3, 1, 5), 60, 49 if view == 'main' else 63, 2)
