"""Fan the blades from a common heel, then tuck the dressed vegetables into each gap."""

import numpy as np

from assets.cookware.board import board
from assets.ingredients.cabbage import (
    AXIS_Z,
    LEAVES,
    filling,
    napa_quarter,
    tissue_material,
)
from core.camera import camera
from core.motion import key


def arch(xyz, angle, pivot, hinge=.68):
    """Bend the white rib over a broad arc, preserving the length of the free blade."""
    x, y, z = xyz.T
    run = np.maximum(0, x-hinge)
    radius = 8.5
    theta = np.minimum(angle, run/radius)
    sn, cs = np.sin(theta), np.cos(theta)
    free = run-radius*theta
    inner = radius+pivot-z
    return np.column_stack((x-run+inner*sn+free*cs, y, pivot+radius-inner*cs+free*sn))


def poses(obj, keys):
    """Sparse absolute sheet poses. Repeated poses hold without duplicating mesh data."""
    times = {}
    for frame, label, coords in keys:
        if label not in times:
            pose = obj.shape_key_add(name=label, from_mix=False)
            sequence = obj.data.shape_keys
            sequence.use_relative = False
            pose.interpolation = 'KEY_LINEAR'
            pose.data.foreach_set('co', coords.astype('f').ravel())
            times[label] = pose.frame
        sequence.eval_time = times[label]
        sequence.keyframe_insert('eval_time', frame=frame)


def flat_sheet(points, spec):
    x, y, h = points
    return np.column_stack((x, y, AXIS_Z-spec.radius+h))


def _tuck(root, material, layer, tilt):
    spec = LEAVES[layer]
    pivot = AXIS_Z-spec.radius
    start = 10 + (4-layer)*12
    for j, (sheet, points) in enumerate(filling(root, layer, material)):
        x, y, h = points
        # A small mound for each gap. Fold the paste in on itself; the cut
        # vegetables keep their individual lengths as they ride the coating.
        t = x/spec.length
        cx = x.mean() if j else x
        offset = y-spec.sweep*t
        mound = np.maximum(.25, 1.25-2.95*(t-.5)**2-.053*offset**2)
        height = mound+h-.405 if j else np.where(
            np.arange(h.size) < h.size//2, mound+.84*(h-.43), .015)
        parcel = np.column_stack((4.3+layer*5.15+x-cx+(cx/spec.length-.5)*4.53,
                                  -10.47+.61*offset, height))
        closed = flat_sheet(points, spec)
        target = arch(closed, tilt, pivot)
        approach = target.copy()
        approach[:, 1] -= 6.05
        approach[:, 2] += .66
        lift = (parcel+approach)/2
        lift[:, 2] += 2.35
        poses(sheet, ((start, 'Portion', parcel), (start+6, 'Lift', lift),
                      (start+11, 'Along edge', approach), (start+23, 'Tucked', target),
                      (82, 'Tucked', target), (92, 'Settling', arch(closed, tilt*.5, pivot)),
                      (101, 'Dressed', closed)))


def tuck(view):
    board()
    root, leaves = napa_quarter((-14.4, 2.9, 0), stuffed=False)
    material = tissue_material()
    for i, (spec, sheets) in enumerate(zip(LEAVES, leaves, strict=True)):
        blade, points = sheets[0]
        tilt = (4-i)*.266
        if tilt:
            pivot = AXIS_Z-spec.radius
            closed = flat_sheet(points, spec)
            half = arch(closed, tilt*.5, pivot)
            opened = arch(closed, tilt, pivot)
            poses(blade, ((3, 'Closed', closed), (11, 'Half open', half), (20, 'Fanned', opened),
                          (82, 'Fanned', opened), (92, 'Half open', half), (101, 'Closed', closed)))
        _tuck(root, material, i, tilt)
    key(root, 85, root.location)
    key(root, 101, (-14.4, 0, 0))
    cam = camera((0, 0, 5.2), 45, 45 if view == 'main' else 61, 13)
    cam.data.keyframe_insert('ortho_scale', frame=85)
    cam.data.ortho_scale = 36
    cam.data.keyframe_insert('ortho_scale', frame=101)
