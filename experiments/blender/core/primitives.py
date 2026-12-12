"""Construct props in centimetres, +Z up and −Y toward the cook."""

from math import cos, sin, tau

import bmesh
import bpy
from mathutils import Vector

from core.materials import mat


def link(name, data, loc, parent=None, rot=(0, 0, 0)):
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.parent = parent
    obj.location = loc
    obj.rotation_euler = rot
    return obj


def group(name, loc=(0, 0, 0), parent=None):
    obj = link(name, None, loc, parent)
    obj.empty_display_size = .4
    return obj


def finish(name, bm, color, loc, parent, bevel, smooth=False, rot=(0, 0, 0)):
    data = bpy.data.meshes.new(name)
    bm.to_mesh(data)
    bm.free()
    obj = link(name, data, loc, parent, rot)
    data.materials.append(mat(color))
    if smooth or bevel:
        data.shade_smooth()
    if bevel:
        lip = obj.modifiers.new('Edge radius', 'BEVEL')
        lip.width = bevel
        lip.segments = 4
        lip.harden_normals = True
        obj.modifiers.new('Surface normals', 'WEIGHTED_NORMAL').keep_sharp = True
    return obj


def mesh(name, verts, faces, color, loc=(0, 0, 0), parent=None, bevel: float = 0, smooth=False):
    bm = bmesh.new()
    points = [bm.verts.new(p) for p in verts]
    for face in faces:
        bm.faces.new([points[i] for i in face])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return finish(name, bm, color, loc, parent, bevel, smooth)


def box(name, loc, size, color, bevel: float = 0, parent=None, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    return finish(name, bm, color, loc, parent, bevel, rot=rot)


def ball(name, loc, radii, color, parent=None, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=1)
    bmesh.ops.scale(bm, vec=Vector(radii), verts=bm.verts)
    return finish(name, bm, color, loc, parent, 0, True, rot)


def cyl(name, loc, radius, depth, color, bevel: float = 0, parent=None, rot=(0, 0, 0), n=48):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=radius, radius2=radius, depth=depth)
    return finish(name, bm, color, loc, parent, bevel, rot=rot)


def lathe(name, profile, color, loc=(0, 0, 0), parent=None, n=80):
    verts, faces = [], []
    last = None
    for r, z in profile:
        ring = list(range(len(verts), len(verts) + n)) if r else [len(verts)] * n
        verts.extend((r * cos(tau * i / n), r * sin(tau * i / n), z) for i in range(n if r else 1))
        if last:
            for i in range(n):
                face = tuple(dict.fromkeys((last[i-1], last[i], ring[i], ring[i-1])))
                if len(face) > 2:
                    faces.append(face)
        last = ring
    return mesh(name, verts, faces, color, loc, parent, smooth=True)


def tube(name, points, radius, color, parent=None):
    data = bpy.data.curves.new(name, 'CURVE')
    data.dimensions = '3D'
    data.bevel_depth = radius
    data.bevel_resolution = 2
    data.use_fill_caps = True
    spline = data.splines.new('POLY')
    spline.points.add(len(points)-1)
    for p, xyz in zip(spline.points, points):
        p.co = (*xyz, 1)
    data.materials.append(mat(color))
    return link(name, data, (0, 0, 0), parent)


def arc(r, start, stop, z, count=32):
    return [(r*cos(a), r*sin(a), z) for a in
            (start + (stop-start)*i/count for i in range(count+1))]


def cutout(name, outline, bottom, top, color, parent, bevel):
    n = len(outline)
    pts = [(x, y, z) for z in (bottom, top) for x, y in outline]
    faces = [tuple(reversed(range(n))), tuple(range(n, 2*n))]
    faces.extend((i-1 if i else n-1, i, n+i, n+(i-1) % n) for i in range(n))
    return mesh(name, pts, faces, color, parent=parent, bevel=bevel)


def sections(name, rings, color, parent, bevel: float = 0):
    """Join equal-length cross sections, closing both ends."""
    n = len(rings[0])
    end = n*(len(rings)-1)
    sides = [(i+j, i+(j+1)%n, i+(j+1)%n+n, i+j+n) for i in range(0, end, n) for j in range(n)]
    return mesh(name, [v for ring in rings for v in ring],
                [tuple(range(n)), tuple(range(end, end+n)), *sides], color, parent=parent, bevel=bevel)
