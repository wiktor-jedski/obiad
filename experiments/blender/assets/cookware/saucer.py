"""Stoneware saucer for discarded herbs."""

from math import tau

from core.primitives import arc, group, lathe, tube


def saucer(location):
    tray = group('Discard saucer', location)
    lathe('Stoneware dish', [(0, 0), (3.28, 0), (3.78, .16), (4.72, 1.24), (4.64, 1.42),
                             (4.37, 1.35), (3.34, .41), (0, .41)], '#739497', parent=tray)
    tube('Stoneware lip', arc(4.6, 0, tau, 1.38, 80), .12, '#a6c8c0', tray)
    return tray
