"""Embossed, quarter-folded kitchen paper. Origin on the contact face."""

from math import cos, sin
from random import Random

from core.materials import finish
from core.primitives import group, mesh


def paper_towel():
    root = group('Folded paper')
    root['role'] = 'soft'
    paper = finish('Quilted pulp', '#fffdf5', .93)
    n = 48
    pitch = n+1
    faces = [(a, a+1, a+pitch+1, a+pitch) for j in range(n) for i in range(n)
             for a in [i+j*pitch]]
    patches = []
    rng = Random(31)
    stains = [(rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(.32, 1.53)) for _ in range(13)]
    for layer in range(3):
        vertices = []
        for j in range(n+1):
            for i in range(n+1):
                x, y = 9*(i/n-.5), 10*(j/n-.5)
                lift = max(0, abs(x)-3)**2*.16+max(0, abs(y)-3)**2*.14
                z = lift*(.8+.26*sin(x*1.6)+.16*cos(y*2.7))
                z += .13*layer+.032*(1+sin(i*1.58)*sin(j*1.58))
                vertices.append((x+.08*layer, y+.14*layer, z))
        sheet = mesh('Paper towel', vertices, faces, paper, parent=root, smooth=True)
        lip = sheet.modifiers.new('Folded ply', 'SOLIDIFY')
        lip.thickness = .086
        lip.offset = 1
        if layer != 2:
            continue
        for shade in ('#f2bbb0', '#df9180', '#ce796c'):
            patches.append(finish('Absorbed juices', shade, .77))
            sheet.data.materials.append(patches[-1])
        for face in sheet.data.polygons:
            x, y, _ = face.center
            density = max(r*r-(x-a)**2-.74*(y-b)**2 for a, b, r in stains)+rng.uniform(-.24, .24)
            if density > 0:
                face.material_index = min(3, 1+int(2*density))
    return root, patches
