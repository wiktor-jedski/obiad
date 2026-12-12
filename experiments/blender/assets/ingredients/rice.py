"""Loose grains, a textured surface for the rice pot, and a rounded serving."""

from math import cos, pi, sin, sqrt, tau
from random import Random

from core.materials import mat
from core.primitives import group, lathe, mesh

WHITE = '#fff3d4'


def rice_surface(parent, radius, count, height):
    """Place grains on a golden-angle spiral. Join them in one editable mesh."""
    rng = Random(489)
    points, faces = [], []
    for i in range(count):
        a = 2.39996*i
        r = radius*sqrt(i/count)
        x, y = r*cos(a), r*sin(a)
        z = height(r)+rng.uniform(-.046, .046)
        yaw = rng.random()*pi
        c, s = cos(yaw), sin(yaw)
        length = rng.uniform(.26, .38)
        base = len(points)
        for k, u in enumerate((-.98, -.47, .47, .98)):
            thickness = .049 if k in (0, 3) else .148
            for j in range(6):
                v = thickness*cos(tau*j/6)
                points.append((x+c*length*u-s*v, y+s*length*u+c*v, z+thickness*sin(tau*j/6)))
                if k:
                    p, q = base+6*k+j, base+6*k+(j+1)%6
                    faces.append((p-6, q-6, q, p))
        faces.extend((tuple(range(base, base+6)), tuple(range(base+18, base+24))))
    surface = mesh('Long grains', points, faces, WHITE, parent=parent, smooth=True)
    for shade in ('#fffaf0', '#eddaa9', '#f7e8c1'):
        surface.data.materials.append(mat(shade))
    for face in surface.data.polygons:
        face.material_index = (face.index//20*61 % 101) % 4
    return surface


def mound_height(radius):
    """Top of the rice above the plate, including the flat area past the mound."""
    return 2.85*sqrt(max(0, 1-(radius/4.5)**2))


def cooked_rice(parent, loc=(0, 0, 0)):
    body = group('Garlic rice', loc, parent)
    arc = [(4.5*cos(i*pi/32), 2.85*sin(i*pi/32)) for i in range(16)]
    lathe('Rice mound', [(0, 0), *arc, (0, 2.85)], WHITE, parent=body)
    rice_surface(body, 4.32, 327, mound_height)
    return body
