"""Rectangular one-cup dry measure with a folded steel rim and flat handle."""

from core.palette import STEEL
from core.primitives import box, group, tube

FLOOR = .04
WIDTH, DEPTH = 5.68, 7.46
HEIGHT = 240/(WIDTH*DEPTH)


def dry_measure(loc):
    cup = group('Dry measure', loc)
    x, y = WIDTH/2, DEPTH/2
    top = HEIGHT+FLOOR
    box('Measure base', (0, 0, FLOOR/2), (WIDTH+.08, DEPTH+.08, FLOOR), STEEL, .018, cup)
    for sign in (-1, 1):
        box('Measure side', (sign*(x+.02), 0, top/2), (.04, DEPTH+.08, top), STEEL, .018, cup)
        box('Measure end', (0, sign*(y+.02), top/2), (WIDTH, .04, top), STEEL, .018, cup)
    tube('Measure rim', [(u, v, top) for u, v in ((x, y), (-x, y), (-x, -y), (x, -y), (x, y))],
         .105, '#e8f3fa', cup)
    box('Handle neck', (x+.72, 0, top-.22), (1.56, 1.17, .24), STEEL, .095, cup)
    box('Measure grip', (x+3.01, 0, top-.2), (3.92, 1.83, .67), '#26555b', .28, cup)
    return cup
