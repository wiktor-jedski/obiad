"""Paired gripping arms sharing a pivot."""

from core.primitives import ball, group, tube


def herb_tongs():
    arms = []
    tongs = group('Bay tongs')
    pivot = (-4., 1.6, 8.31)
    ball('Pivot', pivot, (.36, .44, .36), '#e6bc76', tongs)
    for sign in (-1, 1):
        arm = group('Tong arm', pivot, tongs)
        dy = sign*1.14-pivot[1]
        tube('Steel arm', [(0, 0, 0), (.35, sign*.67, -.72), (3.4, dy+sign*.36, -6.83),
                           (4., dy, -8.16)], .169, '#b7cfd5', arm)
        tube('Silicone grip', [(.52, sign*.68+dy*.054, -1.06), (2., dy*.52+sign*.52, -4.01)], .323, '#336f69', arm)
        ball('Gripping pad', (4., dy, -8.23), (.54, .17, .32), '#437c78', arm)
        arms.append((sign, arm))
    return tongs, arms
