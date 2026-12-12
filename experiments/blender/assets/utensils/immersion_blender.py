"""Two-part stick blender with a flared, fluted guard over the blade."""

from math import cos, sin, tau

from core.palette import BRUSHED_STEEL, INK, STEEL, TEAL
from core.primitives import arc, ball, box, cyl, group, lathe, tube


def immersion_blender():
    motor = group('Immersion blender')
    lathe('Blender bell', [(0, 2.54), (1.34, 1.94), (2.16, 1.15), (2.53, 0), (2.79, 0),
                           (2.74, .71), (2.16, 1.77), (.92, 2.63), (.77, 3.12), (0, 3.12)],
          STEEL, parent=motor)
    for i in range(9):
        a = tau*i/9
        ball('Bell flute', (2.57*cos(a), 2.57*sin(a), .77), (.19, .36, .57), INK, motor, (0, -.41, a))
    cyl('Drive shaft', (0, 0, 6.44), .71, 7.24, BRUSHED_STEEL, .11, motor)
    lathe('Motor housing', [(0, 9.62), (1.31, 9.62), (1.93, 10.04), (2.15, 11.32),
                            (1.79, 13.62), (1.76, 15.62), (2.03, 18.21), (1.81, 19.33),
                            (1.33, 19.62), (0, 19.68)], '#faf3de', parent=motor)
    for z, radius in ((9.67, 1.44), (11.41, 2.07), (19.35, 1.6)):
        tube('Rubber seal', arc(radius, 0, tau, z), .14, TEAL, motor)
    box('Switch surround', (0, -1.7, 15.42), (1.49, .46, 4.07), TEAL, .21, motor)
    for z in (14.63, 16.23):
        ball('Pulse switch', (0, -1.91, z), (.54, .24, .67), INK, motor)
    cyl('Speed selector', (0, 0, 19.79), 1.57, .61, TEAL, .22, motor)
    box('Selector bar', (0, 0, 20.13), (2.37, .45, .34), '#43807e', .14, motor)
    return motor
