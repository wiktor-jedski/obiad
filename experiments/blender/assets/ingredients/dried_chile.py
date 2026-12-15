"""Sections of a wrinkled, dried red pod with a thin wall and pale seeds."""

from math import atan2, cos

from core.materials import mat
from core.primitives import ball, group, lathe

PITCH = .72
RADII = (.08, .19, .29, .41, .47, .54, .58, .54, .45, .34)


def pod_ring(parent, index):
    root = group('Dried chile', parent=parent)
    a, b = RADII[index:index+2]
    h = PITCH/2-.012
    pod = lathe('Dried chile skin', [(a, -h), ((a+b)*.49, 0), (b, h),
                                    (max(0, b-.14), h), (max(0, a-.14), -h), (a, -h)],
                '#b51b09', parent=root, n=20)
    pod.data.materials.append(mat('#f57031'))
    for face in pod.data.polygons:
        face.material_index = int(face.index >= 40)
    for v in pod.data.vertices:
        x, y, z = v.co
        fold = 1+.08*cos(4*atan2(y, x)+.7*index+z)
        t = .5+z/(2*h)
        radius = a+(b-a)*t
        v.co = x*fold+.32*(1-(index+t)/9)**4, z, .8*(radius-y*fold)
    low = min(v.co.z for v in pod.data.vertices)
    for v in pod.data.vertices:
        v.co.z -= low
    if index in (3, 5, 6, 7):
        ball('Dried chile seed', (.05, -.29, .21), (.13, .07, .092), '#ffe596', root)
    return root
