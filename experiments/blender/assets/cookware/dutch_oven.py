"""Shallow cast-iron braiser, Ø30 cm well, with a matching enamel cover."""

from math import tau

from assets.cookware.pot import HANDLE
from assets.cookware.roaster import COPPER
from core.materials import finish, mat
from core.palette import INK, VANILLA
from core.primitives import arc, cyl, group, lathe, tube

FLOOR = .65
SEAT = 8.6
RADIUS = 15.
INTERIOR = [(14., FLOOR), (14.62, .83), (14.92, 1.28), (RADIUS, 1.9), (RADIUS, SEAT)]


def dutch_oven():
    pan = group('Dutch oven')
    enamel = finish('Persimmon enamel', COPPER, .28)
    shell = lathe('Braiser wall', [(0, 0), (13.94, 0), (14.87, .21), (15.44, .75),
                  (15.62, 1.73), (15.68, 8.1), (15.91, 8.27), (15.91, 8.51), (15.8, SEAT),
                  *reversed(INTERIOR), (0, FLOOR)], enamel, parent=pan, n=112)
    shell['cavity'] = INTERIOR
    pan['wall'] = shell.name
    shell.data.materials.append(mat('#ffe6bd'))
    shell.data.materials.append(mat(INK))
    for face in shell.data.polygons:
        if face.index >= 8*112:
            face.material_index = 2 if face.index < 9*112 else 1
    tube('Enamel piping', arc(15.67, 0, tau, 7.79, 112), .082, '#f58646', pan)
    for side in (-1, 1):
        tube('Enamel grip', [(side*(x+6.53), 1.47*y, 6.35+.24*(x-9)) for x, y in HANDLE],
             .72, enamel, pan)
    return pan


def lid(pan):
    cover = group('Braiser lid', (0, 0, SEAT), pan)
    cover['body'] = cover.name
    enamel = finish('Fired pumpkin glaze', '#d65729', .26)
    lathe('Braiser cover', [(0, 1.72), (6.2, 1.58), (11.7, .76), (14.8, 0), (15.88, 0),
          (15.97, .28), (15.82, .56), (15.27, .61), (14.85, .86), (11.15, 1.55),
          (6.15, 2.08), (4.38, 2.16), (0, 2.17)], enamel, parent=cover, n=112)
    for r, z in ((13.83, 1.04), (12.74, 1.25), (11.65, 1.45)):
        tube('Lid channel', arc(r, 0, tau, z, 112), .11, '#f28541', cover)
    cyl('Knob gasket', (0, 0, 2.31), 2.45, .34, VANILLA, .14, cover)
    lathe('Braiser knob', [(0, 2.42), (1.77, 2.44), (1.42, 2.71), (1.29, 3.36), (2.34, 3.88),
          (2.61, 4.26), (2.56, 4.73), (2.05, 4.94), (0, 4.95)], INK, parent=cover)
    return cover
