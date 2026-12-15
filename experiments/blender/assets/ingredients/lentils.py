"""Whole brown lentils: shallow biconvex discs, flecked tan and olive."""

from math import cos, sin, sqrt, tau
from random import Random

from core.materials import mat
from core.primitives import mesh

DRY = ('#b9a15f', '#9c863f', '#ad913a', '#b9aa67', '#98733d')
TOASTED = ('#b48a3b', '#8f6e2d', '#a78331', '#ba9448', '#633124')
COOKED = ('#a97a40', '#805336', '#99713c', '#ba8b5a', '#643c22')


def lentils(parent, radius, count, height, palette=COOKED):
    rng = Random(141)
    points, faces, shades = [], [], []
    profile = ((.42, -.14), (.94, -.05), (1, .015), (.79, .115), (.37, .168))
    for i in range(count):
        a, r = 2.4*i, radius*sqrt((i+.31)/count)
        x, y = r*cos(a), r*sin(a)
        z = height(r)+rng.uniform(-.041, .041)
        seed = rng.uniform(.293, .36)
        turn = rng.uniform(0, tau)
        base = len(points)
        for k, (width, h) in enumerate(profile):
            for j in range(8):
                b = turn+j*tau/8
                u, v = width*seed*cos(b), width*seed*sin(b)
                points.append((x+u, y+v, z+h+u*.16*sin(4*turn)))
                if k:
                    p, q = base+8*k+j, base+8*k+(j+1)%8
                    faces.append((p-8, q-8, q, p))
        faces.extend((tuple(range(base, base+8)), tuple(range(base+32, base+40))))
        # Only the first few seeds touching the hot base start to darken.
        shade = 4 if i%31 == 0 else rng.randrange(4)
        shades.extend([shade]*34)
    obj = mesh('Whole lentils', points, faces, palette[0], parent=parent, smooth=True)
    for color in palette[1:]:
        obj.data.materials.append(mat(color))
    obj.data.polygons.foreach_set('material_index', shades)
    return obj
