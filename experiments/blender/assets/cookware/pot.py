"""Two-handled enamel pot. The interior runs from the flat base to the rolled rim."""

from math import tau

from core.geometry import capacity
from core.materials import mat
from core.palette import ENAMEL
from core.primitives import arc, group, lathe, tube

POT_R = 9.0
POT_FLOOR = .52
STOCK_FLOOR = -6.1
RIM = 6.23
INTERIOR = [(8.64, POT_FLOOR), (8.91, .65), (POT_R, .92), (POT_R, RIM)]
CAPACITY_ML = capacity(INTERIOR)
HANDLE = [(8.92, -2.13), (11.4, -2.13), (11.91, -1.96), (12.2, -1.52),
          (12.2, 1.52), (11.91, 1.96), (11.4, 2.13), (8.92, 2.13)]


def pot(x):
    return _enamel(x, INTERIOR)


def stockpot(x):
    """Deep stockpot with the same lid seat and handle heights as the shallow pot."""
    extra = POT_FLOOR-STOCK_FLOOR
    return _enamel(x, [(r, h-extra) for r, h in INTERIOR[:-1]] + [INTERIOR[-1]])


def _enamel(x, interior):
    body = group('Enamel pot', (x, 0, 0))
    floor = interior[0][1]
    base = floor-POT_FLOOR
    body['base'] = base
    body['floor'] = floor
    profile = [(0, base), (8.35, base), (8.82, base+.09), (9.17, base+.35), (9.35, base+.9),
               (9.35, 6.1), (9.29, RIM), *reversed(interior), (0, floor)]
    shell = lathe('Pot wall', profile, ENAMEL, parent=body)
    shell['cavity'] = interior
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
