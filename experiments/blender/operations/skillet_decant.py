"""Tip a shallow skillet into the large pot; leave the pan upright on its trivet."""

from math import cos, hypot, pi, sin, sqrt, tau

import bpy
from mathutils import Matrix, Vector

from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.cookware.skillet import FLOOR as PAN_FLOOR
from assets.cookware.skillet import skillet
from assets.cookware.trivet import trivet
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.liquids import CUTTER_HALF_HEIGHT, horizontal_cut, liquid
from operations.crostini import frame_camera
from operations.pan_drippings import first_spill, juice_head
from operations.pour import flow, tip_angles
from operations.smoked_skillet import meats, vegetables

JUICE = '#d98529'
HOME = -42.1


def _profile(pan, amount):
    cavity = list(bpy.data.objects[pan['wall']]['cavity'])
    radius, height = cavity[-1]
    cut = horizontal_cut('Skillet juices', [(0, PAN_FLOOR), *cavity, (0, height)], JUICE, pan)
    profile = [(r, h-height) for r, h in cavity]
    start, end = 22, 46
    contact = first_spill(profile, amount)
    angles = tip_angles(profile, start, end, contact)
    pivot = group('Tip over large pot')
    pan.parent = pivot
    pan.rotation_euler.z = pi/2
    poses = {}
    for f in FRAMES:
        lift = ease(f, 2, 15)-ease(f, 95, 105)
        back = ease(f, 81, 102)
        move = ease(f, 10, start)-back
        a = min(1.47, angles.get(f, contact*ease(f, 9, start) if f < start else 1.47*(1-back)))
        x = 3.75-13.51*ease(f, 47, 79)
        z = height+(16-height)*lift
        centre = Vector((HOME+(x-radius*cos(a)-height*sin(a)-HOME)*move, 0,
                         z+radius*sin(a)-height*cos(a)))
        key(pivot, f, centre, (0, a, 0))
        poses[f] = centre, Matrix.Rotation(a, 3, 'Y'), a
        h = juice_head(profile, a, amount, 2*radius) if f < start else 0
        key(cut, f, (centre.x, 0, (z-h if f < end else -2)-CUTTER_HALF_HEIGHT))
    flow('Rendered juices', JUICE, (3.75, 0, 16), 2.9, lambda _: FLOOR+.09, .54, angles, 5)
    return poses


def pot_film(pan, *, meat=True, filling=False):
    depth = .135 if meat else .075
    oil = liquid(cyl('Pan film', (0, 0, FLOOR+depth/2), 13.41, depth,
                     translucent('Reserved juices', JUICE, .56), .046, pan, n=96))
    if filling:
        scale_at(oil, 27, (1, 1, .53) if meat else (0, 0, 0))
        scale_at(oil, 51, (1, 1, 1))


def _layouts(meat):
    if meat:
        for piece in meats():
            x, y, _ = piece.location
            yield piece, Vector((x*.861, y*.91, FLOOR))
        return
    pieces = vegetables()
    caps = sorted((12.21*cos(a), 12.21*sin(a)) for a in ((i+.5)*tau/12 for i in range(12)))
    onions = sorted((r*cos(a), r*sin(a)) for r, n in ((9.28, 16), (6.12, 12), (3.27, 8))
                    for a in (i*tau/n+.43 for i in range(n)))
    for parts, sites, depth in ((pieces[:36], onions, .285), (pieces[36:], caps, .36)):
        for piece, (x, y) in zip(sorted(parts, key=lambda p: p.location.x), sites):
            yield piece, Vector((x, y, FLOOR+depth))


def reserved(*, meat):
    parts = []
    for obj, loc in _layouts(meat):
        obj.location = loc
        parts.append(obj)
    return parts


def _transfer(piece, end, poses, meat):
    start = piece.location.copy()
    yaw = piece.rotation_euler.z
    release = round(63-16*start.x/(7.7 if meat else 11.6))
    # The leading corner, not the centre, rides up the flared wall.
    extent = 1.48 if piece.name.startswith('Cured pork') else 1.04
    lane = start.y
    axis = Matrix.Rotation(yaw, 3, 'Z')
    radial = sqrt(17.76**2-lane**2)
    for f in range(1, release+1):
        origin, rotation, angle = poses[f]
        # Equal downhill speed within a lane keeps the rows in contact order.
        x = max(start.x, radial-.515*(release-f))
        y = lane
        d = hypot(x+extent, abs(y)+extent)
        # A thin film of fat supports each slice, including between sampled pan rotations.
        z = start.z+.055+min(4.21, max(0, d-14.74)*1.61)
        pos = origin+rotation @ Vector((x, y, z))
        key(piece, f, pos, (rotation @ axis).to_euler('XYZ', piece.rotation_euler))
    for dt in range(1, 11):
        t = dt/10
        landing = pos.lerp(end, t)
        landing.z = pos.z+(end.z-pos.z)*t*t
        turn = Matrix.Rotation(angle*(1-t), 3, 'Y') @ axis
        key(piece, release+dt, landing, turn.to_euler('XYZ', piece.rotation_euler))


def decant(view, *, meat):
    trivet(HOME)
    pan = skillet()
    pot = dutch_oven()
    pot_film(pot, meat=meat, filling=True)
    if meat:
        reserved(meat=False)
    poses = _profile(pan, 56 if meat else 42)
    for obj, loc in _layouts(meat):
        _transfer(obj, loc, poses, meat)
    cam = camera((0, 0, 0), 96)
    for f in FRAMES:
        pour = ease(f, 6, 28)-ease(f, 82, 103)
        high = ease(f, 23, 45)-ease(f, 80, 99)
        frame_camera(cam, f, (-26+14*pour, 0, 3+19*pour+6*high), 99+6*pour+7*high,
                     (49 if view == 'main' else 64)-10*pour, 6)
