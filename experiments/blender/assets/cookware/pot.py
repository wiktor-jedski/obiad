"""Two-handled enamel pot. The interior runs from the flat base to the rolled rim."""

from math import tau

from core.geometry import capacity
from core.materials import mat
from core.palette import ENAMEL
from core.primitives import arc, group, lathe, tube

POT_R = 9.0
POT_FLOOR = .52
RIM = 6.23
INTERIOR = [(8.64, POT_FLOOR), (8.91, .65), (POT_R, .92), (POT_R, RIM)]
CAPACITY_ML = capacity(INTERIOR)
HANDLE = [(8.92, -2.13), (11.4, -2.13), (11.91, -1.96), (12.2, -1.52),
          (12.2, 1.52), (11.91, 1.96), (11.4, 2.13), (8.92, 2.13)]


def pot(x):
    body = group('Enamel pot', (x, 0, 0))
    shell = lathe('Pot wall', [(0, 0), (8.35, 0), (8.82, .09), (9.17, .35), (9.35, .9),
                               (9.35, 6.1), (9.29, RIM), *reversed(INTERIOR), (0, POT_FLOOR)], ENAMEL, parent=body)
    shell['cavity'] = INTERIOR
    body['wall'] = shell.name
    shell.data.materials.append(mat('#ffe6bd'))
    for p in shell.data.polygons:
        if p.index >= 6*80:
            p.material_index = 1
    tube('Rolled rim', arc(9.18, 0, tau, 6.2, 96), .23, '#426066', body)
    tube('Enamel piping', arc(9.35, 0, tau, 5.49, 96), .075, '#ffb077', body)
    for side in (-1, 1):
        tube('Ear handle', [(side*a, b, 5.16 + .22*(a-9)) for a, b in HANDLE], .47, ENAMEL, body)
    return body
