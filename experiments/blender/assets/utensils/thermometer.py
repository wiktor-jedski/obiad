"""Analog probe thermometer with dial face and polished insertion stem."""

from math import cos, sin, tau

from core.palette import BRUSHED_STEEL, INK, STEEL, TEAL
from core.primitives import box, cyl, group, lathe


def thermometer():
    tool = group('Meat thermometer')
    needle = lathe('Probe needle', [(0, 0), (.135, .63), (.15, 8.86), (0, 8.86)], STEEL, parent=tool, n=24)
    cyl('Probe ferrule', (0, 0, 8.52), .42, .89, TEAL, .1, tool)
    dial = group('Probe head', (0, 0, 9.83), tool)
    cyl('Dial housing', (0, 0, -.23), 2.49, 1.49, TEAL, .35, dial)
    cyl('Dial bevel', (0, 0, .43), 2.43, .48, BRUSHED_STEEL, .19, dial)
    cyl('Thermometer face', (0, 0, .67), 2.15, .16, '#fff0c8', .07, dial)
    for i in range(-6, 7):
        a = i*tau/16
        box('Dial graduation', (1.77*sin(a), 1.77*cos(a), .77), (.14, .56 if i%2 == 0 else .29, .06),
            INK, .025, dial, (0, 0, -a))
    pointer = group('Gauge', (0, 0, .84), dial)
    box('Gauge hand', (0, .62, .02), (.18, 2.22, .1), '#da4422', .04, pointer)
    cyl('Gauge hub', (0, 0, .11), .26, .21, INK, .07, pointer)
    return tool, needle, pointer
