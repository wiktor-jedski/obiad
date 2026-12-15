"""Combine independent 105-frame actions with hard cuts, preserving their own visibility keys."""

import bpy

from core.camera import camera
from core.motion import key
from core.timing import LAST


def _curves(action):
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                yield from bag.fcurves


def _retime(action, first, last):
    for curve in _curves(action):
        for point in curve.keyframe_points:
            for p in (point.co, point.handle_left, point.handle_right):
                p.x = first+(p.x-1)*(last-first)/(LAST-1)
        curve.update()


def _window(obj, first, last):
    anim = obj.animation_data
    curves = {c.data_path: c for c in _curves(anim.action)} if anim and anim.action else {}
    for prop in ('hide_render', 'hide_viewport'):
        curve = curves.get(prop)
        initial = bool(curve.evaluate(first)) if curve else getattr(obj, prop)
        final = bool(curve.evaluate(last)) if curve else getattr(obj, prop)
        if curve:
            for p in reversed(list(curve.keyframe_points)):
                if p.co.x < first or p.co.x > last:
                    curve.keyframe_points.remove(p, fast=True)
        for frame, value in ((first-1, True), (first, initial), (last, final), (last+1, True)):
            setattr(obj, prop, value)
            obj.keyframe_insert(data_path=prop, frame=frame)


def sequence(view, *segments):
    """Each (last frame, action) gets its own set and camera, at the same physical scale."""
    scene = bpy.context.scene
    master = camera((0, 0, 0), 50)
    first = 1
    for last, action in segments:
        old = set(scene.objects)
        existing = set(bpy.data.actions)
        action(view)
        cam = scene.camera
        for animation in set(bpy.data.actions)-existing:
            _retime(animation, first, last)
        for obj in set(scene.objects)-old:
            if obj.type in ('MESH', 'CURVE'):
                _window(obj, first, last)
        frames = range(first, last+1) if cam.animation_data or cam.data.animation_data else (first, last)
        for f in frames:
            scene.frame_set(f)
            key(master, f, cam.location, cam.rotation_euler)
            master.data.ortho_scale = cam.data.ortho_scale
            master.data.keyframe_insert('ortho_scale', frame=f)
        scene.camera = master
        bpy.data.objects.remove(cam, do_unlink=True)
        first = last+1
    for action in (master.animation_data.action, master.data.animation_data.action):
        for curve in _curves(action):
            for p in curve.keyframe_points:
                if p.co.x in {end for end, _ in segments}:
                    p.interpolation = 'CONSTANT'
    scene.frame_set(1)
