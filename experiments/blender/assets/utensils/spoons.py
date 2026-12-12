"""Empty tasting cup and wooden stirring spoon. The cup rim is at local Z=0."""

from math import tau

from core.palette import STEEL
from core.primitives import arc, ball, group, lathe, tube

OUTSIDE = [(0, -.84), (.66, -.81), (1.14, -.68), (1.53, -.41), (1.74, -.14), (1.8, 0)]
INSIDE = [(1.66, 0), (1.53, -.24), (1.11, -.52), (.6, -.67), (0, -.69)]


def tasting_spoon():
    spoon = group('Tasting spoon')
    lathe('Sample cup', OUTSIDE+INSIDE, STEEL, parent=spoon)
    tube('Polished edge', arc(1.728, 0, tau, 0, 64), .08, '#e1edef', spoon)
    tube('Sample stem', [(1.66, 0, -.16), (2.12, 0, .45), (3.07, 0, 2.13), (8.8, 0, 5.8)], .235, STEEL, spoon)
    tube('Teal grip', [(5.48, 0, 3.68), (9.21, 0, 6.05)], .46, '#3c8281', spoon)
    ball('Spoon end', (9.21, 0, 6.05), (.46, .46, .46), '#3c8281', spoon)
    return spoon


def wooden_spoon():
    spoon = group('Wooden spoon')
    wood = '#be7138'
    head = ball('Beech paddle', (0, 0, 0), (1.21, .53, 2.23), wood, spoon)
    head.rotation_euler.y = .32
    tube('Beech handle', [(.51, 0, 1.07), (1.19, 0, 2.58), (6.16, 0, 10.1)], .43, wood, spoon)
    ball('Beech end', (6.16, 0, 10.1), (.43, .43, .43), wood, spoon)
    tube('Handle band', [(5.24, 0, 8.7), (5.64, 0, 9.3)], .451, '#487e78', spoon)
    tube('Wood grain', [(-.48, -.423, -.8), (-.65, -.419, -.14), (-.28, -.458, .84),
                        (.18, -.371, 1.48)], .052, '#98552e', spoon)
    return spoon
