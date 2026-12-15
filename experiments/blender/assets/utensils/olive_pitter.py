"""Sliding steel punch in a C-shaped frame with a stone exit under the cradle."""

from math import tau

from core.palette import BRUSHED_STEEL, INK, STEEL, TEAL
from core.primitives import arc, box, group, lathe, tube


def pitter():
    frame = group('Olive pitter')
    seat = [(.52, 4.12), (1.13, 4.12), (1.38, 4.44), (1.38, 5.19),
            (1.31, 5.29), (1, 5.29), (.91, 4.92), (.74, 4.68), (.52, 4.51), (.52, 4.12)]
    lathe('Pitting cradle', seat, TEAL, parent=frame)
    tube('Cup rim', arc(1.31, 0, tau, 5.28, 64), .075, '#92d8c8', frame)
    box('Lower arm', (4.15, 0, 4.72), (6.2, 1.59, .93), STEEL, .25, frame)
    box('Grip', (8.59, 0, 4.69), (9.16, 2.01, 1.59), TEAL, .67, frame)
    box('Grip trim', (8.56, 0, 4.71), (8.36, 2.04, .27), INK, .125, frame)
    tube('Pitter arch', [(4.73, 0, 4.97), (4.73, 0, 8.53), (4.31, 0, 9.06),
                         (3.77, 0, 9.28), (.58, 0, 9.28)], .48, STEEL, frame)
    lathe('Punch guide', [(.38, 8.57), (.72, 8.57), (.86, 8.66), (.86, 9.93),
                          (.72, 10.02), (.38, 10.02), (.38, 8.57)], TEAL, parent=frame)
    punch = group('Pitting pin')
    lathe('Steel punch', [(0, 0), (.19, 0), (.29, .21), (.31, 6.44), (0, 6.44)],
          BRUSHED_STEEL, parent=punch)
    lathe('Thumb press', [(0, 6.32), (1.31, 6.32), (1.53, 6.56), (1.51, 6.92),
                          (1.39, 7.07), (.88, 6.97), (0, 6.82)], TEAL, parent=punch)
    tube('Press trim', arc(1.52, 0, tau, 6.66, 64), .067, INK, punch)
    return punch
