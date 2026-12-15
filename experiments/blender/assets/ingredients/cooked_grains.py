"""A low, soft serving held together by starch, with a loose top layer."""

from assets.ingredients import lentils
from assets.ingredients.rice import rice_surface
from core.primitives import group, lathe


def mound(parent, loc, radius, height, color, *, pulses=False):
    root = group('Cooked portion', loc, parent)
    root['role'] = 'soft'

    def level(r):
        return height*(1-.89*(r/radius)**4)

    contour = [(radius*i/20, level(radius*i/20)) for i in range(20, -1, -1)]
    lathe('Served grains', [(0, 0), (radius*.98, 0), *contour], color, parent=root)
    if pulses:
        lentils.lentils(root, radius-.28, round(7.6*radius**2), level)
    else:
        rice_surface(root, radius-.32, round(13*radius**2), level)
    return root
