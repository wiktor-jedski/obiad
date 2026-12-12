"""A measured heaping spoon of wet spice paste or ground spices."""

from math import cos, sin

from core.materials import mat
from core.primitives import lathe


def spoonful(label, color, *, powder=False):
    # Match the well of the shared oval tablespoon, with a dome above the rim.
    profile = [(0, -1.18), (.74, -1.03), (1.28, -.66), (1.64, -.21), (1.67, .04),
               (1.59, .41), (1.34, .68), (.91, .87), (.55, .96), (0, 1.05)]
    mound = lathe(label, profile, color, n=24)
    mound['role'] = 'soft'
    for v in mound.data.vertices:
        x, y, z = v.co
        v.co = x*1.52, y, z+(sin(5*x)*.09+cos(4*y)*.08)*max(0, z)
    mound.data.materials.append(mat('#ac6033' if powder else '#ffba6f'))
    for face in mound.data.polygons:
        if face.index >= 96 and face.index % (7 if powder else 23) == 1:
            face.material_index = 1
    return mound
