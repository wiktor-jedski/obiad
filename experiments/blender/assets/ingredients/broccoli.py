"""A domed broccoli crown. The six cut pieces retain their branching stems and buds."""

from math import cos, pi, sin, tau
from random import Random

import bmesh
import bpy
from mathutils import Vector

from core.materials import mat
from core.primitives import finish, group, link, sections

# Two low forks support a third. Each cut plane is perpendicular to the stalk.
FORKS = ((-2.95, 0, 0), (0, 0, 3.44), (2.95, 0, 0))
STEM = '#9cc459'
# Width, height and reach from the cut face. The outer sprays curl up around the sides.
CROWN = ((2.78, 4.65, 4.61), (2.92, 3.4, 5.32), (3.01, 4.61, 5.44),
         (3.01, 4.39, 5.37), (2.92, 3.35, 5.24), (2.79, 4.81, 4.47))


def stalk(parent):
    root = group('Broccoli stalk', parent=parent)
    root['body'] = root.name
    for x, _, z in FORKS:
        rings = []
        for y, base, size in ((-3.68, 0, 1.22), (-2.82, .17, 1.18), (-2.27, .38, 1.12),
                              (-1.52, .71, 1.03), (-.68, .95, .96), (-.015, 1, .92)):
            ring = []
            for i in range(24):
                a = i*tau/24
                r = size*(1+.055*sin(6*a+base)*sin(pi*base))
                ring.append((x*base+r*cos(a), y, 1.51+z*base+r*sin(a)))
            rings.append(ring)
        sections('Floret branch', rings, STEM, root, .08)
    rings = []
    for y, radius in ((-6.57, 1.46), (-5.14, 1.57), (-3.61, 1.79), (-2.55, 1.97)):
        ring = []
        for i in range(36):
            a = tau*i/36
            r = radius*(1+.046*cos(9*a+.21*y))
            ring.append((r*cos(a), y, 1.51+1.5*sin(a)))
        rings.append(ring)
    trunk = sections('Broccoli trunk', rings, '#a7cc69', root, .1)
    trunk.data.materials.append(mat('#dfedab'))
    trunk.data.polygons[0].material_index = 1
    return root


def _stem(bm, rings):
    previous = None
    for points in rings:
        ring = [bm.verts.new(p) for p in points]
        if previous:
            for i in range(len(ring)):
                bm.faces.new([ring[i-1], ring[i], previous[i], previous[i-1]])
        else:
            bm.faces.new(ring)
        previous = ring
    bm.faces.new(previous)


def _circle(axis, count, phase):
    """Radial directions in the plane normal to a branch."""
    u = axis.orthogonal().normalized()
    v = axis.cross(u)
    for i in range(count):
        a = phase+tau*i/count
        yield u*cos(a)+v*sin(a)


def _bud_mesh():
    # Reuse the same unit mesh for all buds without running an operator on a growing bmesh.
    template = bmesh.new()
    bmesh.ops.create_icosphere(template, subdivisions=1, radius=1)
    template.verts.index_update()
    vertices = [v.co.copy() for v in template.verts]
    faces = [tuple(v.index for v in f.verts) for f in template.faces]
    template.free()
    return vertices, faces


def _branch(bm, start, end, radius):
    rays = list(_circle((end-start).normalized(), 8, 0))
    _stem(bm, ([p+r*d for d in rays] for p, r in ((start, radius), (end, radius*.68))))


def _canopy(bm, index, rng):
    vertices, faces = _bud_mesh()

    def bud(center, radius, shade):
        points = [bm.verts.new(center+v*radius) for v in vertices]
        for face in faces:
            bm.faces.new([points[i] for i in face]).material_index = shade

    # Each secondary stem opens into a smaller copy of the same fan.
    def fan(axis, count):
        yield axis
        for ray in _circle(axis, count-1, rng.random()*tau):
            yield (axis+ray*rng.uniform(1.38, 1.91)).normalized()

    sprays = []

    def spray(base, axis, scale):
        tips = []
        for direction in fan(axis, 4):
            tip = base+.67*scale*direction
            tips.append(tip)
            bud(tip, .48*scale, 1)
            shade = rng.choice((1, 2, 2, 3))
            for normal in fan(direction, 5):
                center = tip+.39*scale*normal
                size = rng.uniform(.25, .31)*scale
                bud(center, size, shade)
                for d in fan(normal, 7):
                    bud(center+d*size, rng.uniform(.108, .153)*scale, rng.choice((shade, shade, 2, 3)))
        sprays.append(tips)

    up = Vector((0, 1, 0))
    for axis in fan(up, 7):
        base = Vector((1.21*axis.x, .98*axis.y, 1.42*axis.z))*rng.uniform(.77, 1.24)
        spray(base, axis, 1)
    # Short side shoots grow below the main florets and turn away from the stem.
    for ray in _circle(up, 5, rng.random()*tau):
        base = Vector((.9*ray.x, -.58+.45*ray.z, 1.16*ray.z))
        spray(base, (ray+.24*up).normalized(), rng.uniform(.65, .82))

    # Fit the whole branching fan, not individual vertices, so the outside buds stay round.
    width, height, reach = CROWN[index]
    for axis, (lower, upper) in enumerate(((.024, width), (.88, reach), (0, height))):
        low = min(v.co[axis] for v in bm.verts)
        high = max(v.co[axis] for v in bm.verts)
        factor = (upper-lower)/(high-low)
        for v in bm.verts:
            v.co[axis] = lower+(v.co[axis]-low)*factor
        for tips in sprays:
            for tip in tips:
                tip[axis] = lower+(tip[axis]-low)*factor

    start = Vector((.65, 1.28, 1.51))
    for tips in sprays:
        joint = start.lerp(sum(tips, Vector())/len(tips), .61)
        _branch(bm, start, joint, .28)
        for tip in tips:
            _branch(bm, joint, tip, .15)


def _build(side, index, cooked):
    bm = bmesh.new()
    _canopy(bm, index, Random(index+155))
    # The flat faces share a cut plane. Keep the grip at the narrow end of each stalk.
    profile = ((0, 0, .92), (.93, .12, .75), (1.51, .33, .61), (1.97, .44, .54))
    angles = [(i-6)*pi/12 for i in range(13)]
    _stem(bm, ([(.012+x+r*cos(a), y, 1.51+r*sin(a)) for a in angles] for y, x, r in profile))
    if side < 0:
        for vertex in bm.verts:
            vertex.co.x *= -1
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    obj = finish('Broccoli floret', bm, '#8dae4b' if cooked else STEM, (0, 0, 0), None, 0, True)
    shades = ('#386d21', '#4b8c2c', '#6ca43a') if cooked else ('#185937', '#287e42', '#5a9e49')
    for color in shades:
        obj.data.materials.append(mat(color))
    return obj


def floret(parent, side, index, *, cooked=False):
    """Origin on the cut stem, extends along +Y. Lateral offset from axis ~1.3 cm."""
    name = f'Broccoli {side} {index%6} {cooked}'
    data = bpy.data.meshes.get(name)
    if data:
        piece = link('Broccoli floret', data, (0, 0, 0), parent)
    else:
        piece = _build(side, index%6, cooked)
        piece.parent = parent
        piece.data.name = name
    piece['body'] = piece.name
    return piece


def head():
    plant = group('Broccoli')
    root = stalk(plant)
    pairs = []
    for i, origin in enumerate(FORKS):
        fork = group('Broccoli fork', origin, plant)
        halves = [floret(fork, side, 2*i+j) for j, side in enumerate((-1, 1))]
        pairs.append((fork, halves))
    return plant, root, pairs
