"""Nut fragments, curled Parmesan gratings and glossy ripe olives."""

from math import cos, sin

from core.materials import finish
from core.primitives import ball, group, sections, tube


def pecan(parent, i):
    root = group('Chopped pecan', parent=parent)
    shell = '#9b4324' if i%2 else '#ad5b2b'
    for side in (-1, 1):
        ball('Pecan kernel', (.09*side, .27*side, .34), (.62, .32, .36), shell, root,
             (0, .16*side, .14*side))
        tube('Nut ridge', [(-.39, .24*side, .54), (-.18, .28*side, .67),
                           (.12, .29*side, .68), (.46, .22*side, .54)], .07, '#efac68', root)
    return root


def parmesan(parent, i):
    root = group('Grated Parmesan', parent=parent)
    for j in range(5):
        length = .61+.19*cos(i+j)
        curl = .16+.09*sin(i+j)
        rings = []
        for k in range(5):
            x = k*.5-1
            z = curl*x*x
            rings.append([(x*length, y, z+h) for y, h in ((-.12, 0), (.11, 0), (.13, .15), (-.12, .19))])
        strip = sections('Parmesan curl', rings, '#fff0b8' if j%2 else '#fff7de', root, .039)
        strip.location = (.2*sin(i+j), .34*((j+1)%3-1), .21*(j//3))
        strip.rotation_euler.z = .5*cos(i-j)
    return root


def black_olive(parent, loc):
    root = group('Black olive', loc, parent)
    root['body'] = root.name
    oil = finish('Olive sheen', '#281f30', .24)
    ball('Ripe olive', (0, 0, .91), (1.14, .87, .91), oil, root)
    ball('Pip scar', (-.87, -.22, 1.38), (.27, .23, .21), '#180f16', root)
    return root
