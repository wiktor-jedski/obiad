"""Individual hulled buckwheat kernels for the scoop, pan and tasting spoon."""

from math import cos, sin, tau

from core.primitives import mesh

GROAT_COLORS = ('#efad56', '#e19446', '#ffd277')


def kernel(name, loc, angle, size, color, parent):
    # A hulled groat has three rounded corners and a central ridge, not a sphere.
    verts = [(size*cos(a), size*sin(a), z) for z in (-.11, .04)
             for a in (angle + i*tau/3 for i in range(3))]
    verts.append((.04, -.03, .24))
    obj = mesh(name, verts, [(0, 1, 2), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5),
                             (3, 4, 6), (4, 5, 6), (5, 3, 6)], color, loc, parent, .06)
    obj['body'] = obj.name
    return obj


def tender_grains(sample):
    """Four cooked kernels inside a spoonful of broth."""
    colors = ('#f5d298', '#f7d8a1', '#e7aa56', '#f4c587')
    for i, xy in enumerate([(-.72, .34), (.41, .67), (.55, -.45), (-.55, -.72)]):
        kernel('Tender buckwheat', (*xy, -.09), i*2.35, .57, colors[i], sample)
