"""Short vegetable brush with flexible sisal bristles and a raised grip."""

from core.palette import TEAL
from core.primitives import box, group, tube


def scrub_brush():
    root = group('Scrub brush')
    box('Beech block', (0, 0, 1.63), (4.72, 1.78, .92), '#bf763e', .32, root)
    tube('Scrubber grip', [(1.44, 0, 1.63), (2.31, 0, 1.94), (4.28, 0, 2.87), (8, 0, 3.24)],
         .55, TEAL, root)
    for i in range(-4, 5):
        for j in range(-1, 2):
            tuft = tube('Sisal', [(.45*i, .53*j, 1.26), (.47*i, .57*j, 0)], .19,
                        '#efa54e' if (i+j)%2 else '#ffe498', root)
            tuft['role'] = 'soft'
    return root
