"""Turned hardwood meat mallet with flat working sole and toothed reverse."""

from core.palette import BRUSHED_STEEL
from core.primitives import box, group, lathe, mesh


def meat_mallet():
    tool = group('Meat mallet')
    lathe('Striking face', [(0, 0), (2.41, 0), (2.59, .1), (2.66, .32), (2.66, .91),
                            (2.42, 1.17), (2.16, 1.31), (2.16, 5.04), (2.5, 5.28),
                            (2.59, 5.52), (2.59, 6), (2.48, 6.14), (0, 6.14)], BRUSHED_STEEL, parent=tool)
    box('Mallet grip', (10.61, 0, 3.19), (20.36, 2.44, 2.75), '#98552f', 1.15, tool)
    for x in (4.11, 18.94):
        box('Grip collar', (x, 0, 3.19), (.51, 2.53, 2.83), '#613926', .24, tool)
    verts, faces = [], []
    for x in range(-2, 3):
        for y in range(-2, 3):
            if x*x+y*y > 5:
                continue
            k = len(verts)
            verts.extend([(.88*x+i, .88*y+j, 6.13) for i, j in
                          ((-.42, -.42), (.42, -.42), (.42, .42), (-.42, .42))])
            verts.append((.88*x, .88*y, 6.84))
            faces.append(tuple(range(k, k+4)))
            faces.extend((k+i, k+(i+1)%4, k+4) for i in range(4))
    mesh('Tenderizing points', verts, faces, '#859daa', parent=tool, bevel=.05)
    return tool
