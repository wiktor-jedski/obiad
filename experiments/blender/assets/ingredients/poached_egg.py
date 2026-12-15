"""A jagged paired shell, elastic white and a whole yolk in the sauce."""

from math import atan2, cos, sin, tau

from assets.ingredients.custard import raw_egg
from core.materials import finish, mat
from core.primitives import mesh


def shell(parent, side):
    n = 48
    verts = []
    faces = []
    for i in range(19):
        u = i/18
        x = side*2.88*sin(1.539*u)
        radius = 2.19*cos(1.539*u)*(1-.105*x/2.88)
        for j in range(n):
            a = tau*j/n
            tooth = (.14*sin(23*a)+.11*cos(13*a)+.081*sin(7*a))*(1-u)**9
            verts.append((x+tooth+side*.014, radius*cos(a), radius*sin(a)))
            if i:
                k = i*n+j
                prev = i*n+(j-1)%n
                faces.append((prev-n, k-n, k, prev))
    faces.append(tuple(range(18*n, 19*n)))
    part = mesh('Broken eggshell', verts, faces, finish('Speckled shell', '#c5864e', .48),
                parent=parent, smooth=True)
    part.data.materials.append(mat('#fff0d4'))
    liner = part.modifiers.new('Shell lining', 'SOLIDIFY')
    liner.thickness = .085
    liner.material_offset = 1
    liner.material_offset_rim = 1
    return part


def egg(parent, index):
    white, yolk = raw_egg(parent)
    white.shape_key_add(name='Albumen')
    pool = white.shape_key_add(name='White in well')
    for v in pool.data:
        x, y, z = v.co
        a = atan2(y, x)
        r = (x/3.95)**2+(y/2.96)**2
        edge = 1+r*(.054*sin(5*a+index)+.042*cos(7*a-2*index))
        v.co = x*edge, y*edge*1.22, z*1.9+.44*r
    for v in white.data.shape_keys.key_blocks[0].data:
        x, y, z = v.co
        v.co = .48*x, .68*y, z*6.86
    return white, yolk, pool
