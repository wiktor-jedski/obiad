"""Low-lipped baking sheet with a rolled edge, sized for the oven rack."""

from assets.cookware.vessel import vessel
from core.materials import finish
from core.primitives import group

FLOOR = .28


def baking_sheet():
    owner = group('Baking sheet')
    profile = [(20.9, 14.6, 1.7, 0), (21.5, 15.15, 2.25, 0), (21.74, 15.39, 2.49, .24),
               (22, 15.65, 2.75, .88), (22.18, 15.83, 2.93, .95), (22.18, 15.83, 2.93, 1.18),
               (21.94, 15.59, 2.69, 1.23), (21.74, 15.39, 2.49, 1.08), (21.5, 15.15, 2.25, .48),
               (21.34, 14.99, 2.09, FLOOR), (21.04, 14.69, 1.79, FLOOR)]
    vessel('Rolled rim', profile, finish('Nonstick', '#50616a', .42, .24), owner)
    return owner
