"""Electric countertop cookers with removable liners, seated lids and rotary controls."""

from math import cos, pi, sin, tau

from assets.cookware.dutch_oven import FLOOR, INTERIOR, RADIUS, SEAT
from core.materials import finish, mat, translucent
from core.palette import BRUSHED_STEEL, INK, STEEL, TEAL, VANILLA
from core.primitives import arc, box, cyl, group, lathe, tube

PRESSURE_SEAT = 14.4
CUP_RADIUS = 12.35


def cooker(*, pressure=False):
    radius = CUP_RADIUS if pressure else RADIUS
    seat = PRESSURE_SEAT if pressure else SEAT
    r, h = radius+2.7, seat-1.6
    body = group('Pressure cooker' if pressure else 'Slow cooker')
    steel = finish('Brushed electric housing', '#9eb6bd', .31, .62)
    outer = [(0, -4.1), (r-1.2, -4.1), (r, -3.2), (r, h), (r-.7, h+.37),
             (r-1.68, h+.37), (r-1.68, 0), (0, 0)]
    lathe('Heating jacket', outer, steel if pressure else TEAL, parent=body)
    cyl('Base trim', (0, 0, -3.75), r+.16, 1.24, INK, .28, body, n=96)
    tube('Insulated rim', arc(r-.31, 0, tau, h, 96), .48, INK, body)
    for side in (-1, 1):
        box('Housing grip', (side*(r+1.86), 0, h-2.63), (4.74, 8.67, 2.3), INK, .89, body)
        box('Grip inlay', (side*(r+1.94), 0, h-1.55), (3.15, 6.69, .35), STEEL, .16, body)
    control = group('Mode selector', (0, -r, (h-3.55)/2), body)
    control.rotation_euler.x = pi/2-.21
    box('Control panel', (0, 0, .13), (13.7, 7.5, 2.3), INK, .96, control)
    dial = group('Mode dial', (-1, 0, 1.34), control)
    cyl('Setting dial', (0, 0, .47), 2.28, 1.45, BRUSHED_STEEL, .24, dial)
    box('Dial index', (0, 1.16, 1.21), (.41, 1.79, .19), INK, .09, dial)
    for i, tone in enumerate((STEEL, '#e1b848', '#e47537', '#ed4829')):
        a = i*.91-1.365
        box('Mode mark', (-1+2.99*sin(a), 2.99*cos(a), 1.31), (.44, .75, .1), tone,
            .045, control, (0, 0, -a))
    pilot = cyl('Power lamp', (4.6, 0, 1.31), .89, .26, '#ff7628', .12, control)
    return dial, pilot


def liner(*, pressure=False):
    body = group('Removable insert')
    r, h = (CUP_RADIUS, PRESSURE_SEAT) if pressure else (RADIUS, SEAT)
    inside = [(r-1, FLOOR), (r-.21, .94), (r, 1.55), (r, h)] if pressure else INTERIOR
    profile = [(0, 0), (r-.44, 0), (r+.49, 1.2), (r+.49, h-1.08), (r+1.2, h-.75),
               (r+1.27, h-.15), (r+1.05, h), *reversed(inside), (0, FLOOR)]
    wall = lathe('Liner', profile, BRUSHED_STEEL if pressure else INK, parent=body, n=96)
    wall.data.materials.append(mat('#849597' if pressure else '#ffedd1'))
    for face in wall.data.polygons:
        if face.index >= 7*96:
            face.material_index = 1
    body['wall'] = wall.name
    wall['cavity'] = inside
    return body


def cooker_lid(*, pressure=False):
    cover = group('Locking cover' if pressure else 'Slow cooker lid')
    r = CUP_RADIUS if pressure else RADIUS
    lathe('Sealing ring', [(r-.18, 0), (r+1.13, 0), (r+1.25, .65), (r+.82, 1.17),
                           (r-.17, 1.26), (r-.18, 0)], INK if pressure else STEEL, parent=cover)
    if pressure:
        lathe('Locking dome', [(0, .44), (r, .44), (r+.43, 1.43), (r-.18, 3.12),
                               (r-2, 3.48), (0, 3.48)], INK, parent=cover)
        box('Bayonet grip', (0, 0, 4.65), (19.8, 3.9, 3.4), STEEL, 1.55, cover)
        for x in (-5.8, 5.8):
            cyl('Valve mount', (x, -5.3, 3.62), 1.37, .4, STEEL, .14, cover)
        cyl('Regulator', (-5.8, -5.3, 4.75), 1.19, 2.07, INK, .24, cover)
        box('Regulator lever', (-7.35, -5.3, 5.21), (3.52, .98, .83), INK, .37, cover)
        pin = cyl('Pressure pin', (5.8, -5.3, 2.79), .84, 2.23, '#eb4928', .2, cover)
        return cover, pin
    glass = translucent('Tempered glass', '#bdd4da', .26)
    lathe('Crock lid glass', [(0, 2.37), (10.55, 1.67), (r, .52), (r, .93),
                              (10.55, 2.05), (0, 2.75)], glass, parent=cover)
    for a in (.27, 1.32, 3.9):
        tube('Lid gleam', arc(13.99, a, a+.52, 1.21), .12, '#def3f7', cover)
    cyl('Knob gasket', (0, 0, 2.78), 2.86, .59, VANILLA, .2, cover)
    cyl('Lid grip', (0, 0, 4.4), 2.3, 3.08, INK, .69, cover)
    return cover, None
