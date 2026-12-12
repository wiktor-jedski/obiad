"""Porcelain platter with a flat serving area."""
from assets.cookware.vessel import vessel
from core.primitives import group

HALF_WIDTH = 13
FLOOR = .5


def platter(label, location):
    plate = group(label, location)
    vessel(label+' porcelain',[(12.6,15,2.1,0),(HALF_WIDTH,15.4,2.5,0),(14.6,17,4.1,1.22),
                (14.63,17,4.1,1.5),(14.3,16.75,3.85,1.55),(12.98,15.45,2.55,.61),
                (12.65,15.1,2.2,FLOOR),(12.2,14.7,1.8,FLOOR)], '#e2e5d8',plate)
    return plate
