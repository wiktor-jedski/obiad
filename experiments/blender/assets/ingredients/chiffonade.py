"""Stacked broad basil leaves and the curled strips left by a fine draw cut."""

from math import cos, pi, sin, sqrt

from core.materials import mat
from core.primitives import cutout, mesh

STRIPS = 11
WIDTH = .31
GREEN = ('#217133', '#449e36', '#2a812b', '#56ac3a')


def basil_stack(i, column):
    """One blade-width from a stack of eight. Each leaf has a distinct edge."""
    verts, faces, shades = [], [], []
    for layer in range(8):
        start = len(verts)
        mid = (i-STRIPS//2)*WIDTH
        for k in range(5):
            dy = (k-2)*WIDTH*.245
            v = (mid+dy)/(WIDTH*STRIPS/2)
            r = sqrt(1-v*v)
            # Plump shoulder at the left, long taper toward the right.
            left = -.48-1.42*r
            right = -.48+2.85*(1-abs(v)**1.45)**.59
            for j in range(11):
                t = j/10
                x = left+(right-left)*t+.108*sin(layer*2.7+column)
                base = .124*layer+.14*r*sin(pi*t)+.06*v*v*sin(t*2*pi)**2
                verts.extend(((x, dy, base), (x, dy, base+.109)))
        for k in range(5):
            for j in range(11):
                p = start+2*(k*11+j)
                if j < 10 and k < 4:
                    faces.extend(((p, p+2, p+24, p+22), (p+1, p+3, p+25, p+23)))
                    vein = i == STRIPS//2 and k in (1, 2)
                    shades.extend((0, 4 if vein else (layer+column)%4))
                if j in (0, 10) and k < 4:
                    faces.append((p, p+1, p+23, p+22))
                    shades.append(layer%4)
                if k in (0, 4) and j < 10:
                    faces.append((p, p+1, p+3, p+2))
                    shades.append(layer%4)
    strip = mesh('Basil stack', verts, faces, GREEN[0], smooth=True)
    for color in (*GREEN[1:], '#97c944'):
        strip.data.materials.append(mat(color))
    for polygon, shade in zip(strip.data.polygons, shades, strict=True):
        polygon.material_index = shade
    strip.shape_key_add(name='Stack')
    curl = strip.shape_key_add(name='Loose cut edges')
    for p, point in enumerate(curl.data):
        layer = p//110
        x, y, z = point.co
        bend = sin(x*1.63+i*.91+column)
        point.co = (x+.14*cos(layer*.78+i), y+(layer-3.5)*.084+.11*bend,
                    z+.042*layer*(1-cos(x*1.68)))
    return strip, curl


def ribbon(i, length, parent=None):
    """A fine strip that curls up slightly from the cut edge."""
    verts, faces = [], []
    for j in range(11):
        t = j/10-.5
        y = .11*sin(5*t+i)
        z = (.14+.09*cos(i))*(1-cos(t*2*pi))
        w = WIDTH*(.56-.55*t*t)
        verts.extend(((t*length, y-w, z), (t*length, y+w, z),
                      (t*length, y+w, z+.097), (t*length, y-w, z+.097)))
        if j:
            for k in range(4):
                a = (j-1)*4+k
                b = (j-1)*4+(k+1)%4
                faces.append((a, b, b+4, a+4))
    faces.extend((range(4), range(40, 44)))
    return mesh('Basil ribbon', verts, faces, GREEN[i%4], parent=parent, smooth=True)


def oregano(i, parent=None):
    return cutout('Oregano', [(-.22, -.04), (.03, -.14), (.26, -.05), (.1, .14), (-.18, .09)],
                  0, .084, ('#8c8a32', '#737527', '#63642b')[i%3], parent, .025)
