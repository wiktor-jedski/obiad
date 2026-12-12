"""Gooseneck tap with an articulated lever."""

from math import cos, pi, sin, tau

from core.primitives import arc, ball, cyl, group, lathe, tube


def faucet(steel):
    tap = group('Gooseneck tap')
    cyl('Tap base', (-10.43, 2.98, 0), 1.36, .51, steel, .12, tap)
    cyl('Mixer', (-10.43, 2.98, 2.23), .92, 4.12, steel, .14, tap)
    for z in (.48, 3.96):
        tube('Mixer trim', arc(.918, 0, tau, z), .055, '#536a73', tap).location = (-10.43, 2.98, 0)
    # Continuous return bend into the aerator, with the spout forward of its base.
    path = [(0, 2.71)]
    for i in range(25):
        a = i*pi/48
        path.append((3.2*(1-cos(a)), 7.79+3.2*sin(a)))
    for i in range(25):
        a = i*pi/48
        path.append((8.54+1.89*sin(a), 9.1+1.89*cos(a)))
    head = group('Tap spout', (0, 0, 1.32), tap)
    tube('Tap neck', [(x-10.43, .36+2.62*(1-x/10.43), z) for x, z in path], .66, steel, head)
    lathe('Aerator', [(0, 8.19), (.69, 8.19), (.78, 8.27), (.78, 9.08), (.73, 9.19),
                      (0, 9.19)], steel, (0, .36, 0), head)
    cyl('Spout seal', (0, .36, 8.37), .79, .13, '#455f68', .034, head)
    lever = group('Tap lever', (-10.43, 2.15, 2.77), tap)
    cyl('Hub', (0, -.19, 0), .64, .79, steel, .12, lever, (pi/2, 0, 0))
    tube('Lever', [(0, -.45, 0), (0, -.61, .57), (0, -.61, 2.42)], .26, steel, lever)
    ball('Lever cap', (0, -.61, 2.42), (.26,)*3, '#6aa7a1', lever)
    return tap, lever
