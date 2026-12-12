"""Chef's knife, local X toward the grip and the flat edge at Z = 0."""

from math import pi

from core.primitives import cyl, group, sections

EDGE_X = (-6.85, 8.35)
EDGE_Z = 0
EDGE_HALF_WIDTH = .113
GRIP_X = (9, 20.85)
GRIP_HALF_WIDTH = .91


def knife():
    tool = group('Chef')

    def profile(name, shape, half, color, bevel):
        return sections(name, [[(x, y, z) for x, z in shape] for y in (-half, half)], color, tool, bevel)

    edge = [(EDGE_X[1], EDGE_Z), (EDGE_X[0], EDGE_Z), (-8, .14), (-9.3, .65),
            (-10.55, 1.71), (-11.55, 3.28)]
    blade = [(-12, 4.65), (-8, 5.05), (-2, 5.35), (7.5, 5.35), (EDGE_X[1], 4.46), *edge]
    profile('Blade', blade, .102, '#a2bac5', .043)
    profile('Edge', [(-11.8, 4), (-10.33, 1.88), (-9, .92), (-7.81, .54),
                     (-6.4, .45), (EDGE_X[1], .45), *edge], EDGE_HALF_WIDTH, '#effaff', .015)
    profile('Spine', [(-11.93, 4.62), (-8, 5.05), (-2, 5.35), (7.8, 5.35),
                      (7.8, 5.02), (-3, 5.03), (-8.2, 4.81)], .125, '#e8f4f5', .03)
    profile('Bolster', [(7.1, 5.44), (9.5, 5.44), (9.5, 3.12), (8.6, 2.52), (7.8, 2.52)], .63, '#d6e0dc', .16)
    handle = [(GRIP_X[0], 5.46), (12, 5.26), (15.3, 5.46), (19.9, 6), (20.55, 5.68),
              (GRIP_X[1], 3.51), (20.28, 3.03), (17.03, 3.2), (13.7, 3), (10.13, 2.64), (GRIP_X[0], 3.08)]
    profile('Walnut handle', handle, GRIP_HALF_WIDTH, '#713b2b', .28)
    for x, z in [(10.8, 4), (14.6, 4.22), (18.7, 4.45)]:
        cyl('Brass pin', (x, 0, z), .32, 1.87, '#efbb79', .057, tool, (pi/2, 0, 0))
    return tool
