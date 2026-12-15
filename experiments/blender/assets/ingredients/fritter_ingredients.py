"""Thick curds, bran and flour with a rough, heaped rather than liquid surface."""

from math import cos, sin, sqrt
from random import Random

import bmesh
from mathutils import Matrix
from mathutils.bvhtree import BVHTree

from assets.ingredients.flour import flour_mound
from core.materials import finish, linear

# Name, material, two flake colours, footprint and height of a settled portion.
PORTIONS = {
    'curds': ('Cottage cheese', '#fff9e4', '#ffffed', '#f4e3ba', 5.86, 5.19, 4.92),
    'bran': ('Oat bran', '#d2a266', '#eac686', '#b7804e', 5.28, 4.62, 4.35),
    'semolina': ('Semolina', '#ffec9e', '#f9d363', '#fff2b9', 4.33, 3.18, 2.45),
    'chickpea': ('Chickpea flour', '#ecb954', '#fed078', '#fac263', 5.13, 3.58, 3.63),
}


def heap(parent, kind):
    rng = Random(556)
    name, base, pale, dark, rx, ry, height = PORTIONS[kind]
    curds = kind == 'curds'
    pile = flour_mound(parent, rng)
    pile.name = name
    if curds:
        pile.active_material = finish(name, base, .3)
    else:
        pile.active_material.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = linear(base)
    for color in (pale, dark):
        pile.data.materials.append(finish(name+' flecks', color, .41 if curds else .78))
    bm = bmesh.new()
    bm.from_mesh(pile.data)
    for point in bm.verts:
        x, y, z = point.co
        point.co = x*rx/2.29, y*ry/2.04, max(0, z+.51)*height/1.82
    # Rest the grains on the actual irregular mound, not its bounding ellipsoid.
    skin = BVHTree.FromBMesh(bm)
    for i in range(158):
        a, r = i*2.39996, .95*sqrt(rng.random())
        x, y = rx*r*cos(a), ry*r*sin(a)
        origin, _, _, _ = skin.ray_cast((x, y, height+1), (0, 0, -1))
        if origin is None:
            continue
        size = rng.uniform(.26, .62) if curds else rng.uniform(.092, .29)
        shape = (size, size*.89, size*.9) if curds else (size*1.14, size*.62, size*.45)
        transform = Matrix.Translation(origin) @ Matrix.Rotation(a*1.7, 4, 'Z')
        transform @= Matrix.Diagonal((*shape, 1.))
        fleck = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1, matrix=transform)
        for p in fleck['verts']:
            p.co.z = max(0, p.co.z)
            for face in p.link_faces:
                face.material_index = 1+int(i%4 == 0)
                face.smooth = True
    bm.to_mesh(pile.data)
    bm.free()
    return pile
