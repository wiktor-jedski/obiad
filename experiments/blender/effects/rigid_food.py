"""Bake contacts on a temporary Blender stage, leaving only editable pose keys."""

import bpy
import numpy as np
from mathutils import Matrix, Vector

from core.geometry import Surface
from core.motion import key
from core.timing import FPS, LAST


def _shape(root, graph):
    parts = [s for o in (root, *root.children)
             if o.type in ('MESH', 'CURVE') and o.get('role') != 'liquid'
             and (s := Surface.evaluated(o, graph)) is not None]
    if len(parts) == 1:
        return parts[0]
    offsets = np.cumsum([0]+[len(p.points) for p in parts])
    return Surface(np.vstack([p.points for p in parts]),
                   np.vstack([p.faces+offset for p, offset in zip(parts, offsets)]))


def _proxy(stage, shape, center, size):
    data = bpy.data.meshes.new('Contact surface')
    data.from_pydata(((shape.points-center)*size).tolist(), [], shape.faces.tolist())
    body = bpy.data.objects.new('Contact', data)
    stage.collection.objects.link(body)
    body.location = center
    return body


def _enable(objects, mode):
    bpy.ops.object.select_all(action='DESELECT')
    for obj in objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.rigidbody.objects_add(type=mode)
    for obj in objects:
        body = obj.rigid_body
        body.use_margin = True
        body.collision_margin = .028 if mode == 'ACTIVE' else .035
        body.collision_shape = 'CONVEX_HULL'
        body.friction = .52
        body.restitution = .015
        body.angular_damping = .56
        body.linear_damping = .34
        body.use_deactivation = False


def _pose(obj, frame, matrix):
    key(obj, frame, matrix.translation, matrix.to_euler('XYZ', obj.rotation_euler))


def bake_contacts(food, vessels, *, release, tool=None, final_only=False):
    """Keep the incoming poses until release, then record contacts at half-frames."""
    window = bpy.context.window
    shot = window.scene
    graph = bpy.context.evaluated_depsgraph_get()
    stage = bpy.data.scenes.new('Contact bake')
    stage.render.fps = 2*FPS
    stage.frame_end = 2*LAST-1
    # Centimetres, with a slower fall so individual turns read at recipe scale.
    stage.gravity.z = -645 if tool else -480
    obstacles = list(vessels)
    if tool:
        utensil, stroke = tool
        obstacles.extend((part, stroke) for part in utensil.children)
    bodies, walls, offsets = [], [], []
    try:
        for piece in food:
            shape = _shape(piece, graph)
            center = (shape.lo+shape.hi)/2
            bodies.append(_proxy(stage, shape, center, 1.018 if tool else 1.032))
            offsets.append(Matrix.Translation(-Vector(center)) @ piece.matrix_world)
        for obj, motion in obstacles:
            wall = _proxy(stage, _shape(obj, graph), (0, 0, 0), 1.)
            walls.append(wall)
            if motion:
                for n in range(1, stage.frame_end+1):
                    _pose(wall, n, motion((n+1)/2))
        window.scene = stage
        _enable(bodies, 'ACTIVE')
        _enable(walls, 'PASSIVE')
        for wall in walls[:len(vessels)]:
            wall.rigid_body.collision_shape = 'MESH'
        for wall, (_, motion) in zip(walls, obstacles):
            wall.rigid_body.kinematic = motion is not None
        world = stage.rigidbody_world
        world.point_cache.frame_end = stage.frame_end
        world.use_split_impulse = True
        world.substeps_per_frame = 12 if tool else 24
        world.solver_iterations = 34
        for n in range(1, stage.frame_end+1):
            stage.frame_set(n)
            if final_only and n != stage.frame_end:
                continue
            # Play the settling path at 3× on contact. A direct blend cuts through supports.
            frame = (n+1)/2
            frame = max(frame, release+(frame-1)/3)
            for piece, body, offset in zip(food, bodies, offsets):
                pose = body.matrix_world @ offset
                if final_only:
                    piece.matrix_world = pose
                else:
                    _pose(piece, frame, pose)
    finally:
        window.scene = shot
        objects = [*bodies, *walls]
        tracks = {o.animation_data.action for o in walls if o.animation_data}
        bpy.data.batch_remove(ids=[stage, *objects, *tracks, *(o.data for o in objects)])
