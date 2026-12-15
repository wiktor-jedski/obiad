"""A spring-steel crêpe spatula. Long tapered blade, crank outside the food."""

from core.materials import finish
from core.palette import BRUSHED_STEEL, TEAL
from core.primitives import box, cutout, cyl, group, sections

DEPTH = .12


def crepe_turner():
    tool = group('Crêpe turner')
    steel = finish('Spring steel', BRUSHED_STEEL, .35, .43)
    half = [(0, .53), (.22, 1.07), (.88, 1.58), (2.35, 1.93), (7.4, 2.12),
            (13.55, 2.01), (15.22, 1.74), (16.44, .68)]
    cutout('Flexible blade', half+[(x, -y) for x, y in reversed(half)], 0, DEPTH, steel, tool, .057)
    sections('Offset shank', [[(x, -w, z), (x, w, z), (x, w, z+h), (x, -w, z+h)]
                              for x, w, z, h in ((16.3, .67, 0, DEPTH), (16.8, .66, .16, .21),
                                                 (18.2, .65, 3.19, .32), (19, .73, 3.46, .33),
                                                 (21, .71, 3.46, .33))], steel, tool, .055)
    box('Turner handle', (24.81, 0, 3.61), (11.4, 2.47, 1.65), TEAL, .79, tool)
    for x in (20.88, 23.1):
        cyl('Brass pin', (x, 0, 4.42), .235, .09, '#eab073', .04, tool)
    return tool
