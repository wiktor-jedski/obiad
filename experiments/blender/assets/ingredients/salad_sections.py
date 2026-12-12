"""Fitted sections for slicing, quartering and chopping on a board."""

from math import cos, pi, sin, sqrt, tau

from core.materials import mat
from core.primitives import ball, cutout, cyl, group, sections, tube

ROUND = .76
BITE = 2.22
CHOP = 1.24


def salad_round(loc, index, *, bulb):
    """The trimmed red onion and cucumber both show the cut face toward the cook."""
    root = group('Onion round' if bulb else 'Cucumber round', loc)
    front = -.5*ROUND+.012
    rings = []
    for j in range(7):
        y = front*(1-j/3)
        r = 2.64*sqrt(1-(((index-3.5)*ROUND+y)/3.35)**2) if bulb else 1.83
        h = .85*r if bulb else r
        rings.append([(r*cos(k*tau/48), y, h*(1+sin(k*tau/48))) for k in range(48)])
    skin = sections('Red skin' if bulb else 'Green rind', rings, '#922857' if bulb else '#237341',
                    root, .025)
    skin.data.materials.append(mat('#ffd7eb' if bulb else '#b8e271'))
    for face in skin.data.polygons[:2]:
        face.material_index = 1
    if bulb:
        x, y, z = rings[0][0]
        for size in (.17, .39, .62, .83, .96):
            tube('Onion layer', [(size*x*cos(k*tau/48), y+.055, z*(1+size*sin(k*tau/48)))
                                 for k in range(49)], .087, '#922857', root)
    else:
        cyl('Seed centre', (0, front, 1.83), 1.15, .034, '#e1f3a5', .01, root, (pi/2, 0, 0))
        for i in range(3):
            a = i*tau/3
            for off in (-.26, .26):
                ball('Pip', (.69*cos(a+off), front-.014, 1.83+.69*sin(a+off)),
                     (.34, .026, .114), '#fef6cb', root, (0, -a, 0))
    return root


def tomato_bite(loc, index, side):
    """One segment of a tomato quarter, with gel and seeds on both faces."""
    root = group('Tomato chunk', loc)
    rings = []
    for j in range(9):
        y = BITE*(j/8-.5)*.986
        radius = sqrt(3.43**2-((index-1)*BITE+y)**2)
        rings.append([(side*.016, y, 0)] + [(side*(.016+radius*cos(k*pi/32)), y, radius*sin(k*pi/32))
                                             for k in range(17)])
    fruit = sections('Tomato peel', rings, '#db3423', root, .075)
    fruit.data.materials.append(mat('#ff6643'))
    for face in fruit.data.polygons:
        if face.index < 2 or (face.index-2) % 18 in (0, 17):
            face.material_index = 1
    for ring in (rings[0], rings[-1]):
        _, y, r = ring[-1]
        ball('Tomato gel', (side*r*.38, y, r*.38), (.186*r, .016, .29*r),
             '#c52312', root, (0, side*.67, 0))
        for k in (-1, 0, 1):
            ball('Golden seed', (side*r*(.38+.104*k), y*1.012, r*(.38-.105*k)),
                 (.056*r, .02, .032*r), '#ffbf67', root, (0, -.62*side, 0))
    return root


def pepper_bite(loc, index, side):
    """Paired curved panels of a hollow, seeded bell pepper, cavity up."""
    root = group('Pepper chunk', loc)
    profile = [(.02, .21), (.67, .04), (1.38, 0), (1.82, 0), (2.31, .17), (2.84, .64),
               (3.17, 1.31), (3.22, 2.48), (2.57, 2.43), (2.47, 1.53), (2.22, 1.04),
               (1.66, .72), (.81, .78), (.35, 1.06), (.02, 1.17)]
    rings = []
    for j in range(9):
        y = BITE*(j/8-.5)*.986
        u = (index-1+y/BITE)/1.5
        rings.append([(side*x*(1+.08*u-.29*u**4), y, z*(1-.35*u**4)) for x, z in profile])
    panel = sections('Pepper skin', rings, '#398336', root, .073)
    panel.data.materials.append(mat('#85c344'))
    panel.data.materials.append(mat('#bfdf71'))
    for face in panel.data.polygons:
        if face.index < 2 or (face.index-2) % len(profile) >= 7:
            face.material_index = 2 if (face.index-2) % len(profile) in (12, 13) else 1
    return root


def parsley_section(loc, index, column):
    """A portion of a sprig between two strokes. The leaflets branch off a common stem."""
    root = group('Parsley segment', loc)
    r = CHOP/2-.012
    tube('Parsley stalk', [(0, -r, .09), (0, r, .09)], .09, '#8fc441', root)
    for side in (-1, 1):
        color = ('#469631', '#357e29', '#58a12a')[(column+side+index)%3]
        half = [(.02, -.56), (.37, -.46), (.56, -.21), (.61, -.36), (1.05, -.13),
                (.91, .04), (1.28, .11), (1.6, .54), (1.12, .55), (.84, .38),
                (.75, .59), (.39, .39), (.02, -.22)]
        size = .64 if index == 0 else .86+.14*cos(side*column+index*2.7+side)
        cutout('Parsley leaflet', [(side*x*size, y) for x, y in half], 0, .136, color, root, .038)
        tube('Leaf vein', [(side*x*size, y, .125) for x, y in ((.05, -.38), (.5, .01), (1.29, .41))],
             .03, '#8aba43', root)
    return root
