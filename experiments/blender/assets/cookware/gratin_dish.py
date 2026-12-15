"""Shallow 21 × 16 cm oven dish with integral ear handles."""

from assets.cookware.vessel import vessel
from core.materials import finish
from core.primitives import box, group

FLOOR = .62
RIM = 5.26
WIDTH = 10.55
DEPTH = 8.04


def gratin_dish():
    dish = group('Gratin dish')
    glaze = finish('Lagoon glaze', '#438684', .22)
    vessel('Stoneware', [(10, 7.5, 1.4, 0), (10.59, 8.09, 1.99, 0),
           (10.95, 8.45, 2.35, .29), (11.12, 8.62, 2.52, .66),
           (11.49, 8.99, 2.89, 4.89), (11.48, 8.98, 2.88, 5.11),
           (11.34, 8.84, 2.74, RIM), (11, 8.50, 2.4, RIM),
           (10.88, 8.38, 2.28, 5.11), (10.64, 8.14, 2.04, .85),
           (WIDTH, DEPTH, 1.95, FLOOR), (10.4, 7.9, 1.8, FLOOR)], glaze, dish)
    for side in (-1, 1):
        box('Ceramic handle', (side*12.39, 0, 4.69), (2.91, 6.84, .93), glaze, .44, dish)
        for i in range(-2, 3):
            box('Grip rib', (side*12.66, i, 5.15), (1.45, .29, .15), '#74b7af', .074, dish)
    return dish
