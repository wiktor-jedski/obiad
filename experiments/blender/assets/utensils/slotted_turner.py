"""Wide perforated fish slice for lifting a single layer from hot fat."""

from core.palette import BRUSHED_STEEL, STEEL, TEAL
from core.primitives import ball, box, cutout, group, sections, tube

THICKNESS = .18


def slotted_turner():
    tool = group('Fish slice')
    lip = [(0, 0), (0, .03), (-.88, THICKNESS), (-1.35, THICKNESS), (-1.35, 0)]
    sections('Turner lip', [[(x, y, z) for y, z in lip] for x in (-6.22, 6.22)],
             BRUSHED_STEEL, tool, .014)
    for i in range(-6, 7):
        box('Turner rib', (.98*i, -5.82, THICKNESS/2), (.65, 9.16, THICKNESS), STEEL, .064, tool)
    heel = [(-6.21, -10.26), (-6.21, -10.44), (-4.2, -11.2), (4.2, -11.2),
            (6.21, -10.44), (6.21, -10.26)]
    cutout('Turner heel', heel, 0, THICKNESS, BRUSHED_STEEL, tool, .04)
    tube('Turner shaft', [(0, -11.18, .31), (0, -11.38, .73), (0, -11.56, 7.8),
                          (0, -12.06, 9.5), (0, -18.38, 15.17)], .32, BRUSHED_STEEL, tool)
    tube('Turner grip', [(0, -12.42, 9.83), (0, -19.86, 16.51)], .81, TEAL, tool)
    ball('Turner cap', (0, -19.86, 16.51), (.81,)*3, TEAL, tool)
    return tool
