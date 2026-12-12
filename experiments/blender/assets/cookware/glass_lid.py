"""Domed lid with its shoulder resting on the enamel pot's rolled rim."""


from assets.cookware.pot import POT_R
from core.materials import translucent
from core.palette import ENAMEL, INK, STEEL
from core.primitives import arc, cyl, group, lathe, tube

SEAT = 6.2 + .23


def glass_lid():
    lid = group('Glass lid')
    r = POT_R
    lathe('Lid collar', [(r-.37, -.36), (r-.21, -.36), (r-.21, 0), (r+.42, 0),
                         (r+.46, .22), (r+.22, .39), (r-.34, .48), (r-.52, .23)], STEEL, parent=lid)
    glass = translucent('Heatproof glass', '#aad0d5', .24)
    lathe('Glass dome', [(0, 2.09), (3.3, 1.96), (6.8, 1.22), (8.64, .19),
                         (8.74, .41), (6.87, 1.45), (3.31, 2.18), (0, 2.32)], glass, parent=lid)
    for start, length in ((.35, .57), (2.23, .42), (2.74, .17)):
        tube('Glass gleam', arc(7.84, start, start+length, .99), .082, '#e1f4ee', lid)
    cyl('Lid washer', (0, 0, 2.28), 1.37, .22, STEEL, .09, lid)
    lathe('Enamel knob', [(0, 2.32), (.83, 2.32), (.74, 3.09), (1.54, 3.34),
                         (1.69, 3.73), (1.49, 4.04), (.93, 4.17), (0, 4.2)], ENAMEL, parent=lid)
    cyl('Vent eye', (-4.2, 3.1, 1.84), .42, .25, STEEL, .08, lid)
    cyl('Steam vent', (-4.2, 3.1, 1.98), .24, .04, INK, .01, lid)
    return lid
