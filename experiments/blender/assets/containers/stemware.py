"""Clear stemmed wine glass, pivot at the centre of its fire-polished lip."""

from math import tau

from core.materials import translucent
from core.primitives import arc, group, lathe, tube

WELL = [(1.15, -8.13), (2.12, -7.87), (3.03, -7.29), (3.68, -6.34),
        (3.99, -5.28), (4.11, -4.18), (4.15, -2.44), (4.15, 0)]


def wine_glass():
    goblet = group('Stemware')
    glass = translucent('Crystal', '#b6dce0', .23)
    rim = translucent('Polished edge', '#cae8eb', .79)
    outer = [(r+.14, z-.18 if z < -6 else z) for r, z in WELL]
    lathe('Wine glass', [(0, -8.42), *outer, *reversed(WELL), (0, WELL[0][1])], glass, parent=goblet)
    tube('Glass lip', arc(4.22, 0, tau, 0, 96), .088, rim, goblet)
    lathe('Glass stem', [(0, -15.6), (3.25, -15.6), (3.39, -15.55), (3.36, -15.39),
                         (2.79, -15.32), (1.11, -15.19), (.55, -14.98), (.32, -14.51),
                         (.29, -9.32), (.52, -8.68), (.96, -8.38), (0, -8.28)], rim, parent=goblet)
    tube('Crystal gleam', [(r*.64, -r*.769, z) for r, z in outer[2:-1]], .07, '#e1fbfa', goblet)
    return goblet
