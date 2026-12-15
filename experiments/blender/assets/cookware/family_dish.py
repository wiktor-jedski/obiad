"""Wide, shallow enamel casserole: room for six cutlets on one layer."""

from assets.cookware.roaster import COPPER
from assets.cookware.vessel import vessel
from core.materials import finish, mat
from core.palette import VANILLA
from core.primitives import box, group

FLOOR = .65
RIM = 5.25


def family_dish():
    root = group('Family casserole')
    enamel = finish('Paprika enamel', COPPER, .28)
    shell = vessel('Enamel casserole', [
        (17, 11, 1.5, 0), (17.95, 11.95, 2.45, 0), (18.62, 12.62, 3.12, .48),
        (18.98, 12.98, 3.48, 4.81), (19.16, 13.16, 3.66, 5.04), (19.03, 13.03, 3.53, RIM),
        (18.56, 12.56, 3.06, RIM), (18.41, 12.41, 2.91, 4.99), (18.04, 12.04, 2.54, 1.18),
        (17.82, 11.82, 2.32, .76), (17.49, 11.49, 1.99, FLOOR), (17.24, 11.24, 1.74, FLOOR),
    ], enamel, root)
    shell.data.materials.append(mat(VANILLA))
    for p in shell.data.polygons:
        if p.index >= 6*40 and p.index != len(shell.data.polygons)-2:
            p.material_index = 1
    for s in (-1, 1):
        box('Flared handle', (s*20.06, 0, 4.67), (2.94, 7.24, .92), enamel, .42, root)
        for j in range(3):
            box('Thumb ridge', (s*(19.62+.54*j), 0, 5.12), (.24, 5.21, .16), '#e67842', .074, root)
    return root
