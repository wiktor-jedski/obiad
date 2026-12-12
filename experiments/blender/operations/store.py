"""Nest wrapped quarters, snap the gasket shut, rest overnight and chill."""

from math import pi

import bpy
from mathutils import Vector

from assets.appliances.refrigerator import refrigerator
from assets.containers.food_box import FLOOR, STORE, container, snap_lid
from assets.fixtures.window import kitchen
from core.camera import camera
from core.materials import linear, translucent
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.tray_water import pool
from operations.wrap import folded_quarter


def _quarters(box):
    # The four portions share the baked mesh data of the actual final fold.
    source = folded_quarter((0, 0, 0))
    bundles = []
    for i, (sx, sy) in enumerate(((-1, 1), (1, 1), (1, -1), (-1, -1))):
        root = source
        if i:
            root = group('Wrapped quarter')
            for obj in source.children:
                part = obj.copy()
                bpy.context.scene.collection.objects.link(part)
                part.parent = root
        root.parent = box
        root['body'] = root.name
        # Put the two rounded ends in the centre of each row.
        root.location = (13.32*sx, 6.66*sy, FLOOR)
        root.rotation_euler.z = pi if sx > 0 else 0
        bundles.append((root, sx, sy))
    return bundles


def _packed():
    box = container(STORE)
    _quarters(box)
    snap_lid(box)
    return box


def pack(view):
    box = container(STORE)
    for i, (bundle, sx, sy) in enumerate(_quarters(box)):
        start = 2+15*i
        x, y, z = bundle.location
        turn = bundle.rotation_euler.z
        key(bundle, start-10, (x+sx*(2.5 if not i else 31), y, 10.11), (0, 0, turn-.19*sx))
        key(bundle, start+3, (x, y, 9.18), (0, 0, turn))
        key(bundle, start+15, (x, y, z), (0, 0, turn))
    lid, clips = snap_lid(box)
    key(lid, 63, (0, 26, 29))
    key(lid, 79, (0, 0, 13.42))
    key(lid, 89, (0, 0, STORE.rim))
    for side, clip in clips:
        key(clip, 89, rot=(0, -side*pi/2, 0))
        key(clip, 98, rot=(0, 0, 0))
    camera((0, 0, 7.24), 50, 36 if view == 'main' else 45, 8)


def overnight(view):
    horizon, sky, lamps = kitchen()
    _packed()
    # The food stays closed and still. Evening, night and the next morning
    # pass across the window and the same soft light falls on the counter.
    lights = tuple((obj.data, obj.data.energy) for obj in bpy.context.scene.objects if obj.type == 'LIGHT')
    for frame, low, high, lit, daylight, color in (
        (1, '#ffdc9b', '#93b5da', .02, 1, (1, .88, .68)),
        (21, '#f58664', '#475293', .16, .65, (1, .69, .49)),
        (39, '#345497', '#121c4e', .8, .26, (.48, .63, 1)),
        (64, '#293b66', '#0b1136', .58, .2, (.42, .58, 1)),
        (84, '#efa082', '#626dad', .08, .74, (1, .82, .78)),
        (102, '#fff3d3', '#67b9ee', 0, 1, (.91, .98, 1)),
    ):
        for socket, value in ((horizon, linear(low)), (sky, linear(high)), (lamps, lit)):
            socket.default_value = value
            socket.keyframe_insert('default_value', frame=frame)
        for light, energy in lights:
            light.energy, light.color = daylight*energy, color
            light.keyframe_insert('energy', frame=frame)
            light.keyframe_insert('color', frame=frame)
    camera((0, 0, 7.61), 49, 21 if view == 'main' else 25)


def chill(view):
    refrigerator()
    box = _packed()
    key(box, 1, (-13, -22, 3.14))
    key(box, 23, (0, -14.6, 2.92))
    key(box, 50, (0, 17.76, 1.26))
    key(box, 58, (0, 17.76, 0))
    juice = pool(box, STORE, 'Collecting juices', translucent('Chile brine', '#dd4519', .81), 1.45)
    for frame in FRAMES:
        t = ease(frame, 59, 99)
        scale_at(juice, frame, (min(1, 2.4*t), min(1, 1.87*t), t))
    cam = camera((0, -4, 7), 72, 17 if view == 'main' else 20, -12)
    key(cam, 10, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=10)
    key(cam, 81, cam.location+Vector((0, 21.76, -2.72)))
    cam.data.ortho_scale = 45
    cam.data.keyframe_insert('ortho_scale', frame=81)
