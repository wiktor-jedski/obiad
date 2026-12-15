"""Lift one skillet, slide the cooked batch over its curved wall, and return it empty."""

from math import cos, sin, sqrt

import bpy
import numpy as np
from mathutils import Matrix, Vector

from assets.cookware.trivet import trivet
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from effects.rigid_food import _shape
from operations.crostini import frame_camera
from operations.vegetable_skillets import (
    mushrooms,
    onions,
    scallions,
    station,
    zucchini,
)

REST = -40


def _pose(f):
    lift = ease(f, 4, 17)-ease(f, 90, 103)
    reach = ease(f, 11, 33)-ease(f, 76, 96)
    turn = 1.26*(ease(f, 12, 36)-ease(f, 74, 94))
    slide = min(1., max(0., (f-34)/34))
    lip = 2.85-18.7*slide
    center = Vector((REST+reach*(lip-REST-17.5*cos(turn)-4.37*sin(turn)), 0,
                     lift*6.13+17.5*sin(turn)+4.37*(1-cos(turn))))
    return center, turn


def _cross(obj, profile, graph, *, small):
    target = obj.location.copy()
    yaw = obj.rotation_euler.z
    x, y = target.x-.69*small, target.y+.72*(not small)
    end = round(51-1.6*x)
    # Track the support of the actual cut on the increasingly steep flared wall.
    shape = _shape(obj, graph)
    points = shape.points-np.array(target)
    # A long edge can straddle the roll while both vertices are clear.
    # Sample those edges at wire-gauge spacing, not just at the cut corners.
    edges = np.concatenate((shape.faces[:, :2], shape.faces[:, 1:], shape.faces[:, ::2]))
    a, b = np.unique(np.sort(edges, axis=1), axis=0).T
    delta = points[b]-points[a]
    lengths = np.linalg.norm(delta, axis=1)
    n = np.ceil(lengths/.072).astype(int)
    edge = np.repeat(np.arange(len(n)), np.maximum(0, n-1))
    count = np.arange(len(edge))-np.cumsum(np.maximum(0, n-1))[edge]+n[edge]
    points = np.vstack((points, points[a[edge]]+delta[edge]*(count/n[edge])[:, None]))
    dx, dy, dz = points.T
    rim = sqrt(17.6**2-y*y)
    outer = rim+(.81 if small else 2.1)
    start = end-(outer-x)/.97
    rate = 4 if small else 2
    for n in range(rate, rate*end+1):
        f = n/rate
        origin, angle = _pose(f)
        along = min(outer, x+max(0., f-start)*.97)
        tilt = -1.02*ease(along, rim-4.1, rim-.25)
        px = along+dx*cos(tilt)+dz*sin(tilt)
        pz = dz*cos(tilt)-dx*sin(tilt)
        wall = np.interp(np.hypot(px, dy+y)+.053, *profile)
        height = float(np.max(wall-pz))+.012
        pos = origin+Matrix.Rotation(angle, 3, 'Y') @ Vector((along, y, height))
        rot = Matrix.Rotation(angle+tilt, 3, 'Y') @ Matrix.Rotation(yaw, 3, 'Z')
        key(obj, f, pos, rot.to_euler('XYZ', obj.rotation_euler))
    for dt in range(1, 10):
        t = dt/9
        point = pos.lerp(target, t)
        point.z = pos.z+(target.z-pos.z)*t*t
        rot = Matrix.Rotation((angle+tilt)*(1-t), 3, 'Y') @ Matrix.Rotation(yaw, 3, 'Z')
        key(obj, end+dt, point, rot.to_euler('XYZ', obj.rotation_euler))


def transfer(view, *, ingredient):
    pan = station()
    layer = group('Sautéed vegetables')
    layer['inside'] = pan['wall']
    bed = []
    onions(layer, bed)
    mushrooms(layer, bed)
    if ingredient == scallions:
        zucchini(layer, bed, combined=True)
    source = station(second=True, heat=None, oil=False)
    trivet(REST)
    axis = group('Tilt over mushroom pan')
    source.parent = axis
    cam = camera((0, 0, 0), 86)
    for n in range(2, 211):
        f = n/2
        position, tilt = _pose(f)
        key(axis, f, position, (0, tilt, 0))
        if n%2:
            continue
        lift = ease(f, 10, 30)-ease(f, 76, 97)
        frame_camera(cam, f, (-20+7*lift, 3.75+3.45*lift, 4.7+14.2*lift), 90+15*lift,
                     (37 if view == 'main' else 53)-8*lift, -7)
    profile = np.array(bpy.data.objects[source['wall']]['cavity']).T
    # Switch from the conical wall to the inner face of the steel roll.
    profile[0, -3:] = (17.2, 17.22, 17.32)
    items = ingredient(None, bed, combined=True)
    graph = bpy.context.evaluated_depsgraph_get()
    for obj in items:
        _cross(obj, profile, graph, small=ingredient == scallions)
