"""Round pastry brush and broader flat oil brush. Pivot at the bristle tips."""

from math import cos, sin, tau

from core.palette import TEAL
from core.primitives import box, cyl, group, lathe


def pastry_brush(*, wide=False):
    tool = group('Pastry brush')
    if wide:
        box('Brush ferrule', (0, 0, 3.64), (1.09, 4.12, 1.84), TEAL, .34, tool)
        tips = [(x, .31*(i-6)) for x in (-.17, .17) for i in range(13)]
        bottom, length, radius, strand = 4, 17.8, .69, .166
    else:
        cyl('Brush ferrule', (0, 0, 2.45), .52, 1.14, TEAL, .11, tool)
        tips = [(0, 0), *((.29*cos(i*tau/8), .29*sin(i*tau/8)) for i in range(8))]
        bottom, length, radius, strand = 2.81, 11.6, .39, .123
    for i, (x, y) in enumerate(tips):
        cyl('Bristle', (x, y, bottom*.4), strand, bottom*.8,
            '#dc8135' if i%3 else '#ffc161', .07, tool, n=12)
    lathe('Brush handle', [(0, bottom), (.84*radius, bottom), (radius, bottom+.75),
                           (radius*.76, length*.72), (radius*1.17, length-.89),
                           (radius*1.11, length-.32), (radius*.84, length-.11), (0, length)],
          '#ad532a', parent=tool, n=36)
    cyl('Ferrule band', (0, 0, bottom+.69), radius*1.09, .41, '#cdd5d3', .08, tool)
    return tool
