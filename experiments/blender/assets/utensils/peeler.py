"""Y peeler. Origin at the working edge, blade across X, grip toward the cook."""

from core.palette import BRUSHED_STEEL, STEEL, TEAL
from core.primitives import box, group, tube


def peeler():
    tool = group('Y peeler')
    box('Peeler blade', (0, 0, .13), (4.38, .11, .26), BRUSHED_STEEL, .044, tool)
    box('Blade guard', (0, 0, .71), (4.38, .16, .29), STEEL, .06, tool)
    for side in (-1, 1):
        x = side*2.15
        tube('Peeler fork', [(x, 0, .26), (x, 0, 1.18), (x*.92, -.16, 1.53),
                            (x*.24, -.82, 2.64), (0, -1.02, 2.97)], .18, STEEL, tool)
    tube('Grip ferrule', [(0, -.99, 2.8), (0, -1.42, 3.74)], .51, BRUSHED_STEEL, tool)
    box('Peeler grip', (0, -2.97, 6.72), (1.7, 1.18, 7.72), TEAL, .54, tool, (.475, 0, 0))
    for z in (4.05, 4.68, 5.31):
        box('Thumb rest', (0, -2.24-.51*(z-4.05), z), (1.21, .19, .23), '#316965', .08,
            tool, (.475, 0, 0))
    return tool
