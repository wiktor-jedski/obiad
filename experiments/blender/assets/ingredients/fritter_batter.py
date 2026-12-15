"""One deformable bed of bound curds or grated vegetables in the large stoneware bowl."""

from math import cos, hypot, sin, sqrt, tau
from random import Random

import bmesh
from mathutils import Matrix

from assets.cookware.salad_bowl import FLOOR
from core.materials import finish, mat
from core.primitives import lathe

COLORS = {38: '#edbf78', 40: '#f4cb69', 43: '#c4d966'}
FLECKS = {38: ('#fff5cd', '#d2a15b', '#418339'), 40: ('#ffe198', '#f5781e', '#488133'),
          43: ('#dded91', '#86ac4a', '#44652f')}


def surface(x, y):
    radius = hypot(x, y)
    folds = .12*sin(2*x+.83*y)+.087*cos(2.5*y-.83*x)+.075*sin(3*x-1.6*y)
    return 3.65+folds-.011*radius**2-.59*max(0, radius-8.5)**2


def batter(meal, parent=None):
    """The flecks are embedded in the skin, sharing its scoop and fold deformations."""
    profile = [(0, FLOOR), (9.6, FLOOR), (10.02, 1.03), (10.13, 1.23)]
    profile.extend((10*i/32, 2) for i in range(32, -1, -1))
    bed = lathe('Fritter batter', profile, finish('Egg binder', COLORS[meal], .36), parent=parent)
    bed['role'] = 'soft'
    for color in FLECKS[meal]:
        bed.data.materials.append(mat(color))
    bm = bmesh.new()
    bm.from_mesh(bed.data)
    for p in bm.verts:
        x, y, z = p.co
        if z == 2:
            p.co.z = max(1.33, surface(x, y))
    rng = Random(meal)
    for i in range(202):
        a = i*2.39996
        r = 8.53*sqrt(rng.random())
        x, y = r*cos(a), r*sin(a)
        slot = 3 if i%7 == 0 else 2 if i%3 == 0 else 1
        length = rng.uniform(.26, .56) if meal == 38 or slot == 3 else rng.uniform(.69, 1.45)
        width = rng.uniform(.21, .4) if meal == 38 and slot == 1 else .185
        transform = Matrix.Translation((x, y, surface(x, y)-.08)) @ Matrix.Rotation(rng.random()*tau, 4, 'Z')
        transform @= Matrix.Diagonal((length, width, .23, 1.))
        flake = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1, matrix=transform)
        for v in flake['verts']:
            for face in v.link_faces:
                face.material_index = slot
                face.smooth = True
    bm.to_mesh(bed.data)
    bm.free()
    return bed
