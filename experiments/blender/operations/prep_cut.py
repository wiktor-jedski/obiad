"""A clean camera cut between independent tasks in one instruction."""

import bpy

from core.camera import camera
from core.motion import hidden_at, key


def cut_to_station(frame, first, second, build):
    """Switch the visible set at the cut, keeping each station at true scale."""
    scene = bpy.context.scene
    a = camera(*first)
    before = set(scene.objects)
    build()
    b = camera(*second)
    for obj in scene.objects:
        if obj.type in ('MESH', 'CURVE'):
            hidden_at(obj, frame-1, obj not in before)
            hidden_at(obj, frame, obj in before)
    key(b, frame, b.location, b.rotation_euler)
    key(b, frame-1, a.location, a.rotation_euler)
    b.data.keyframe_insert('ortho_scale', frame=frame)
    b.data.ortho_scale = a.data.ortho_scale
    b.data.keyframe_insert('ortho_scale', frame=frame-1)
    bpy.data.objects.remove(a, do_unlink=True)
