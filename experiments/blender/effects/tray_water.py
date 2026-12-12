"""A pool with rounded corners, and its horizontal free surface during a pour."""

from assets.containers.food_box import FLOOR
from assets.cookware.vessel import vessel
from core.primitives import box
from effects.liquids import CUTTER_HALF_HEIGHT, cut_liquid, liquid


def pool(parent, size, name, color, depth):
    x, y, _, r = size
    fluid = liquid(vessel(name, [(x-.33, y-.33, r-.33, 0), (x-.08, y-.08, r-.08, .14*depth),
                                 (x-.035, y-.035, r-.035, .96*depth),
                                 (x-.04, y-.04, r-.04, depth)], color, parent))
    fluid.location.z = FLOOR
    return fluid


def tipping_pool(parent, size, color):
    fluid = pool(parent, size, 'Reserved brine', color, size.rim-FLOOR)
    plane = box('Brine level', (0, 0, 0), (64, 64, 2*CUTTER_HALF_HEIGHT), color)
    cut_liquid(fluid, plane, 'INTERSECT')
    return plane
