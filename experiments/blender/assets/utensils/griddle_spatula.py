"""Offset steel spatula. Pivot at the underside of the sliding edge."""

from core.materials import finish
from core.palette import BRUSHED_STEEL, TEAL
from core.primitives import box, cutout, cyl, group, tube


def spatula():
    tool = group('Offset spatula')
    steel = finish('Polished stainless', BRUSHED_STEEL, .35, .37)
    cutout('Spatula blade', [(0, -2.37), (.31, -2.68), (6.41, -2.64), (8.21, -.86),
                            (8.21, .86), (6.41, 2.64), (.31, 2.68), (0, 2.37)],
           0, .145, steel, tool, .065)
    for y in (-.43, 0, .43):
        tube('Cranked neck', [(8.14, y, .125), (8.62, y, .44), (10.4, y, 4.66),
                              (11.4, y, 5.44), (13.4, y, 5.44)], .208, steel, tool)
    box('Spatula handle', (17.43, 0, 5.44), (10.4, 2.16, 1.73), TEAL, .77, tool)
    for x in (13.79, 15.43):
        cyl('Brass rivet', (x, 0, 6.29), .255, .13, '#eab073', .05, tool)
    return tool
