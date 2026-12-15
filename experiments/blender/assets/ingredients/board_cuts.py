"""Rigid sections that fit together before the knife reaches them."""

from math import cos, pi, sin, sqrt

from core.materials import mat
from core.primitives import cyl, group, sections, tube

MOON_PITCH = 1.32
DICE_PITCH = 1.08


def mushroom_section(loc, i):
    """Return the section and its bottom height; the two end caps have no stem."""
    piece = group('Mushroom slice', loc)
    # A continuous chestnut skin and two cut faces on each cap.
    y0 = i-3
    rings = []
    for j in range(7):
        y = y0+.012+.976*j/6
        r = sqrt(9.02-y*y)
        rings.append([(r*cos(a*pi/24), y-y0-.5, 2.27+.94*r*sin(a*pi/24)) for a in range(25)]
                     + [(-.93*r, y-y0-.5, 2.05), (.93*r, y-y0-.5, 2.05)])
    cap = sections('Chestnut cap', rings, '#ad6035', piece, .04)
    cap.data.materials.append(mat('#ffe6bc'))
    for face in cap.data.polygons[:2]:
        face.material_index = 1
    if i in (0, 5):
        return piece, 2.05
    stem = []
    for y in (-.484, 0, .484):
        w = sqrt(4.5-(y+y0+.5)**2)*.61
        stem.append([(x*w, y, z) for x, z in [(-.9, 0), (-1, .2), (-.8, 1.65), (-1, 2.26),
                                                (1, 2.26), (.8, 1.65), (1, .2), (.9, 0)]])
    sections('Stem', stem, '#fff0d6', piece, .06)
    for side in (-1, 1):
        for face in (-1, 1):
            w = sqrt(9.02-(y0+.5+face*.488)**2)
            tube('Gills', [(side*w*t, face*.401, 2.33+.14*sin(t*pi)) for t in (.37, .54, .77, .87)],
                 .092, '#6d3925', piece)
    return piece, 0.


def _growth_ring(root, name, radius, depth, y, color, half=True):
    points = [(radius*cos(j*pi/32), y, depth+radius*sin(j*pi/32)) for j in range(33 if half else 65)]
    tube(name, points, .052, color, root)


def onion_half_moon(half, i, *, count=5):
    """Divide the same onion into thinner slices without changing its span."""
    r = 3.42
    pitch = MOON_PITCH*5/count
    p = group('Half moon', (0, (i-(count-1)/2)*pitch, 0), half)
    half_rings = []
    for j in range(8):
        y = (-.647+1.294*j/7)*5/count
        rad = sqrt(r*r-(p.location.y+y)**2)
        half_rings.append([(rad*cos(k*pi/32), y, rad*sin(k*pi/32)) for k in range(33)])
    body = sections('Sweet onion', half_rings, '#fbefca', p, .052)
    body.data.materials.append(mat('#ffffe6'))
    for face in body.data.polygons[:2]:
        face.material_index = 1
    for sign in (-1, 1):
        # Thin slices still need room for the full radius of both ring strokes.
        y = sign*min(.647*5/count-.043, pitch/2-.052)
        rad = sqrt(r*r-(p.location.y+y)**2)
        for k in (.35, .63, .87):
            _growth_ring(p, 'Growth ring', k*rad, .05, y, '#c6a567')
    p['body'] = p.name
    return p


def vegetable_round(loc, i, *, leek):
    piece = group('Leek' if leek else 'Carrot', loc)

    def radius(y):
        return 1.78 if leek else 1.02+.103*(i+y+.5)

    rings = []
    for y in (-.538, .538):
        r = radius(y)
        rings.append([(r*cos(k*pi/24), y, r*(1+sin(k*pi/24))) for k in range(48)])
    skin = ['#e1e9ab', '#bcdb77', '#82b952', '#52953c', '#297641'][min(i//2, 4)]
    sections('Allium' if leek else 'Root', rings, skin if leek else '#f67a22', piece, .03)
    for sign in (-1, 1):
        y = .538*sign
        r = radius(y)
        if leek:
            for k in (.27, .53, .78):
                _growth_ring(piece, 'Leek ring', k*r, r, y*.92, '#eaffb5' if i >= 4 else '#92ae4f', False)
        else:
            cyl('Heart', (0, y, r), r*.56, .023, '#ffab3d', 0, piece, (pi/2, 0, 0))
    return piece


def aromatic_die(loc, i, j, rows, columns, width, color, *, onion):
    """One wedge in the grid of cuts across an onion or garlic clove."""
    piece = group('Onion dice' if onion else 'Garlic dice', loc)
    angles = [pi*(j+v/5)/columns for v in range(6)]
    rings = []
    for k in range(6):
        u = (i+.01+.98*k/5)/rows
        radius = width*sqrt(1-(2*u-1)**2)
        if not onion:
            radius *= 1.21-u*.65
        curve = [(radius*cos(t), .12+radius*sin(t)) for t in angles]
        ring = [(curve[0][0], 0), *curve, (curve[-1][0], 0)]
        rings.append([(xx, (u*rows-i-.5)*DICE_PITCH, zz) for xx, zz in ring])
    cut = sections('Aromatic', rings, color, piece, .018)
    cut.data.materials.append(mat('#ffede6' if onion else '#ffffea'))
    for poly in cut.data.polygons:
        if poly.index < 2 or (poly.index-2)%8 in (0, 6):
            poly.material_index = 1
    return piece
