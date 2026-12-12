"""Steel tablespoon with an oval bowl and teal handle."""

from math import tau

from core.palette import STEEL
from core.primitives import arc, box, group, lathe, tube

ASPECT = 1.54
INTERIOR = [(0, -1.29), (.81, -1.14), (1.39, -.76), (1.72, -.24), (1.79, 0)]


def tablespoon(parent=None):
    spoon = group('Tablespoon', parent=parent)
    spoon['body'] = spoon.name
    profile = [(0, -1.48), (.91, -1.3), (1.5, -.91), (1.88, -.34), (1.95, -.04),
               (1.91, .04), *reversed(INTERIOR)]
    bowl = lathe('Spoon bowl', profile, STEEL, parent=spoon)
    bowl.scale.x = ASPECT
    edge = tube('Spoon lip', arc(1.87, 0, tau, .017, 64), .088, '#e0f6f7', spoon)
    edge.scale.x = ASPECT
    box('Spoon stem', (6, 0, -.09), (6.55, .81, .36), STEEL, .17, spoon)
    box('Spoon handle', (11.64, 0, -.09), (8.04, 1.39, .68), '#4f9690', .32, spoon)
    return spoon
