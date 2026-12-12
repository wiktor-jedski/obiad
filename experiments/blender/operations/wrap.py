"""Fold flexible leaves, carrying the filling around the same crease."""

from math import pi

import numpy as np

from assets.cookware.board import board
from assets.ingredients.cabbage import AXIS_Z, LEAVES, napa_quarter
from core.camera import camera
from core.motion import ease, key


def _fold(points, radius, angle, hinge, axis_z):
    """Lay a fixed length along a straight, circular crease and tangent.

    Distance s is measured along each leaf's neutral fibre, not the inside
    of the fold. Successively larger radii let the layers slide past each
    other instead of stretching one mesh to fit over another.
    """
    s, y, h = points
    # Lift in a broad arc, tightening only as the tips turn back toward the heel.
    slack = 4.0 * (1-ease(angle, 1.5, pi))
    radius += slack
    beyond = np.maximum(0, s - hinge)
    theta = np.minimum(angle, beyond / radius)
    tangent = beyond - radius * theta
    sn, cs = np.sin(theta), np.cos(theta)
    return np.column_stack((s - beyond + (radius-h)*sn + tangent*cs,
                            y, axis_z + slack - (radius-h)*cs + tangent*sn))


def fold_leaf(sheets, radius, start, end, *, hinge=9.5, axis_z=AXIS_Z):
    """Bend the blade and all its toppings together over the given frame range."""
    for obj, points in sheets:
        basis = obj.shape_key_add(name='Open')
        keys = obj.data.shape_keys
        keys.use_relative = False
        basis.interpolation = 'KEY_LINEAR'
        for frame in range(start, end+1):
            if frame > start:
                pose = obj.shape_key_add(name=f'Bend {frame}', from_mix=False)
                coords = _fold(points, radius, pi * ease(frame, start, end), hinge, axis_z)
                pose.data.foreach_set('co', coords.astype('f').ravel())
                pose.interpolation = 'KEY_LINEAR'
            keys.eval_time = (frame - start) * 10
            keys.keyframe_insert('eval_time', frame=frame)


def folded_quarter(loc):
    """Bake the last pose of the wrap, including all of the filling."""
    root, leaves = napa_quarter(loc)
    for spec, sheets in zip(LEAVES, leaves, strict=True):
        for obj, points in sheets:
            coords = _fold(points, spec.radius, pi, 9.5, AXIS_Z)
            obj.data.vertices.foreach_set('co', coords.astype('f').ravel())
    return root


def wrap(view):
    board()
    _, leaves = napa_quarter((-14.4, 0, 0))
    intervals = [(7, 42)]*3 + [(43, 71), (71, 101)]
    for spec, sheets, frames in zip(LEAVES, leaves, intervals, strict=True):
        fold_leaf(sheets, spec.radius, *frames)
    cam = camera((0, 0, 5.2), 36, 45 if view == 'main' else 61, 13)
    # Follow the last lift and settle before the tip lands.
    key(cam, 79, loc=cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=79)
    cam.location.x -= 8.15
    cam.location.z -= 1.7
    key(cam, 98, loc=cam.location)
    cam.data.ortho_scale = 24
    cam.data.keyframe_insert('ortho_scale', frame=98)
