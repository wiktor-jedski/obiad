"""Open right-hinged refrigerator. The middle glass shelf is at Z = 0."""

import bpy

from core.materials import translucent
from core.palette import BRUSHED_STEEL, MINT, STEEL
from core.primitives import box, cyl, group, lathe, link


def refrigerator():
    body = group('Refrigerator')
    white, liner = '#e5f1f6', '#bcdae6'
    aqua = translucent('Frosted acrylic', '#a8d7df', .47)
    box('Cold wall', (0, 38, 6), (50, 3, 60), liner, .8, body)
    box('Roof liner', (0, 18, 30), (49, 37, 5), white, .7, body)
    for side in (-1, 1):
        box('Foam insulation', (side*24, 18.5, 5), (3.4, 38, 60), white, .67, body)
        box('Door stop', (side*23.8, -.47, 5), (1.36, .34, 58), STEEL, .15, body)
        for z in (-12, 0, 21):
            box('Shelf channel', (side*22.2, 19, z-1.11), (1.25, 34, 1.76), liner, .36, body)
    for z in (0, 21):
        box('Glass shelf', (0, 19.8, z-.47), (44.24, 33.4, .94), aqua, .23, body)
        box('Shelf trim', (0, 3.09, z-.69), (44.4, 1.47, 1.37), white, .32, body)
        box('Shelf edge', (0, 2.37, z-.88), (43, .18, .24), STEEL, .075, body)
    box('Crisper drawer', (0, 20, -8.97), (43.8, 33, 14), aqua, .58, body)
    box('Drawer pull', (0, 3.23, -3.4), (42, 1.76, 2.39), white, .64, body)
    box('Finger recess', (0, 2.39, -3.71), (14, .26, .8), STEEL, .13, body)
    box('Chiller', (0, 36, 16.77), (25, 2.1, 5.34), white, .71, body)
    for i in range(-7, 8):
        box('Vent', (i*1.41, 34.93, 16.78), (.49, .19, 2.11), '#7693a8', .083, body)
    box('Freezer door', (0, -2.54, 37.9), (51, 4.65, 20), '#79acae', 1.46, body)
    box('Freezer pull', (-9.8, -5.36, 31.7), (21, 2.38, 1.53), BRUSHED_STEEL, .51, body)
    door = group('Open fridge door', (25.3, -1.12, 0), body)
    door.rotation_euler.z = 1.83
    box('Door shell', (-25.36, -2.47, 1.2), (50.91, 4.4, 52), '#79acae', 1.08, door)
    box('Door liner', (-25.33, -.54, 1.16), (47.4, 2.4, 48), white, .62, door)
    for z in (-17.5, 3.24):
        box('Door tray', (-25.8, 4.29, z), (44, 8.82, 1.28), white, .44, door)
        for side in (-1, 1):
            box('Tray end', (-25.8+side*21.6, 4.23, z+3.7), (.8, 9.11, 7.79), liner, .33, door)
        box('Clear rail', (-25.8, 8.55, z+4), (43.7, .74, 7.48), aqua, .25, door)
        box('Rail lip', (-25.8, 8.55, z+7.61), (44, 1, .77), white, .25, door)
    for x, cap in ((-12, '#5d93b3'), (-19, '#df7755')):
        lathe('Milk bottle', [(0, 0), (2.64, 0), (3.03, .41), (3.06, 9.74), (2.84, 11.01),
                              (1.79, 12.63), (1.64, 14.36), (0, 14.36)], '#fffae5', (x, 4.58, 3.88), door)
        cyl('Bottle cap', (x, 4.58, 18.22), 1.89, 1.04, cap, .17, door)
    lamp = bpy.data.lights.new('Cold light', 'AREA')
    lamp.color = (.62, .84, 1)
    lamp.energy = 4300
    lamp.size = 17
    link('Fridge light', lamp, (0, 14, 19), body)
    box('Light diffuser', (0, 14, 19.66), (15.83, 7.52, .78), MINT, .34, body)
    return body
