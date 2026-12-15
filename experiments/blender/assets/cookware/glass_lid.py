"""Domed glass lids with a shoulder bearing on the rolled rim."""


from assets.cookware.pot import POT_R
from core.materials import translucent
from core.palette import ENAMEL, INK, STEEL
from core.primitives import arc, cyl, group, lathe, tube

SEAT = 6.2 + .23
SKILLET_SEAT = 4.37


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
    return _hardware(lid, -4.2, 3.1)


def skillet_lid():
    return wide_lid(17.5)


def wide_lid(r):
    """Flat bearing band leaves clearance above a shallow pan's handle socket."""
    lid = group('Glass lid')
    lathe('Lid collar', [(r-.53, .14), (r-.29, 0), (r+.28, 0), (r+.38, .23),
                         (r+.26, .39), (r-.34, .48), (r-.53, .14)], STEEL, parent=lid)
    glass = translucent('Heatproof glass', '#aad0d5', .24)
    lathe('Glass dome', [(0, 2.09), (.38*r, 1.96), (.76*r, 1.22), (r-.36, .19),
                         (r-.26, .41), (.76*r+.07, 1.45), (.38*r+.01, 2.18), (0, 2.32)],
          glass, parent=lid)
    for start, length in ((.35, .57), (2.23, .42), (2.74, .17)):
        tube('Glass gleam', arc(.87*r-.1, start, start+length, .99), .082, '#e1f4ee', lid)
    return _hardware(lid, -.47*r, .34*r)


def _hardware(lid, x, y):
    cyl('Lid washer', (0, 0, 2.28), 1.37, .22, STEEL, .09, lid)
    lathe('Enamel knob', [(0, 2.32), (.83, 2.32), (.74, 3.09), (1.54, 3.34),
                         (1.69, 3.73), (1.49, 4.04), (.93, 4.17), (0, 4.2)], ENAMEL, parent=lid)
    cyl('Vent eye', (x, y, 1.84), .42, .25, STEEL, .08, lid)
    cyl('Steam vent', (x, y, 1.98), .24, .04, INK, .01, lid)
    return lid
