"""Slender coring spoon with a raised handle and an oval, shallow scoop."""

from math import tau

from core.palette import BRUSHED_STEEL, TEAL
from core.primitives import arc, ball, group, lathe, tube


def corer():
    tool = group('Coring spoon')
    cup = lathe('Scooping edge', [(0, 0), (.28, .02), (.52, .16), (.69, .37), (.74, .53),
                                 (.72, .62), (.64, .62), (.51, .29), (.26, .17), (0, .14)],
                BRUSHED_STEEL, parent=tool, n=32)
    cup.scale.x = 1.53
    edge = tube('Scoop rim', arc(.68, 0, tau, .61), .042, '#f4ffff', tool)
    edge.scale.x = 1.53
    tube('Curved neck', [(.93, 0, .52), (1.36, 0, .82), (2.34, 0, 2.64), (4.4, 0, 4)],
         .212, BRUSHED_STEEL, tool)
    tube('Scoop grip', [(3.2, 0, 3.2), (9.16, 0, 7.12)], .5, TEAL, tool)
    ball('Scoop end', (9.16, 0, 7.12), (.5, .5, .5), TEAL, tool)
    return tool
