"""Wine vinegar in green glass and individual golden drops."""

from math import tau

from core.materials import translucent
from core.palette import MINT
from core.primitives import arc, ball, cyl, group, lathe, tube
from effects.liquids import horizontal_cut, liquid


def vinegar_bottle(*, color='#ebc76b'):
    bottle = group('Wine vinegar')
    glass = translucent('Green glass', '#9cceb1', .22)
    neck = [(0, -11.9), (1.94, -11.9), (2.23, -11.67), (2.23, -5.1), (2.08, -4.4),
            (1.71, -3.78), (.93, -3.11), (.75, -2.64), (.75, 0)]
    inner = [(r*.9, z+.19 if z < -11 else z) for r, z in neck]
    lathe('Glass bottle', [*neck, *reversed(inner)], glass, parent=bottle)
    for z, r, thick in ((-.17, .81, .17), (-1.63, .76, .12), (-11.6, 2.16, .12)):
        tube('Glass band', arc(r, 0, tau, z, 64), thick, MINT, bottle)
    pale = color == '#ebc76b'
    plane = horizontal_cut('Pale vinegar' if pale else 'Dark vinegar', [*inner, (0, 0)], color, bottle)
    cyl('Parchment label', (0, 0, -8.17), 2.25, 4.86, '#fff1cb', .04, bottle)
    for z in (-6.07, -10.26):
        tube('Label rule', arc(2.25, 0, tau, z), .062, '#65895c', bottle)
    emblem = group('Vineyard', parent=bottle)
    emblem.rotation_euler.z = -.55
    for i in range(3):
        for j in range(3-i):
            x = (j-1+i*.5)*.81
            ball('White grape' if pale else 'Black grape', (x, -(2.25**2-x*x)**.5, -7.78-i*.74),
                 (.418, .17, .419), '#87a442' if pale else '#653551', emblem)
    leaf = ball('Vine leaf', (.38, -2.27, -6.99), (.7, .16, .31), '#347345', emblem)
    leaf.rotation_euler.y = -.43
    return bottle, plane


def vinegar_drop():
    drop = liquid(group('Vinegar drop', (-2.8, 0, 10.76)))
    lathe('Golden dash', [(0, -.65), (.43, -.57), (.58, -.25), (.56, .05), (.34, .41), (0, .97)],
          '#e4ac21', parent=drop, n=28)
    ball('Droplet gleam', (-.23, -.45, .07), (.142, .112, .246), '#fff4bd', drop)
    return drop
