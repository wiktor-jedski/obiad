"""Sections of peeled aromatics, thin root planks and hollow green onions."""

from math import cos, pi, sqrt

from core.materials import mat
from core.primitives import box, group, lathe, sections

MINCE_PITCH = .46
STICK_WIDTH = .33
SCALLION_LENGTH = 3


def minced(loc, row, rows, col, columns, *, ginger):
    """Partition each lobe into small, irregular dice that initially fit together."""
    piece = group('Minced ginger' if ginger else 'Minced garlic', loc)
    rings = []
    cross_section = [2*(col+k/3)/columns-1 for k in range(4)]
    for i in range(4):
        u = (row+.015+.97*i/3)/rows
        y = (.97*i/3-.485)*MINCE_PITCH
        if ginger:
            # A short peeled knob, with a second bulge at the root end.
            width = (1.32+.19*cos(11*u))*sqrt(1-(1.83*u-.9)**2)
            offset = .2*cos(6*u)
        else:
            width = 1.53*sqrt(1-(2*u-1)**2)*(1.27-.88*u)
            offset = .52*u*u
        arc = [(offset+width*v, .13+.86*width*sqrt(max(0, 1-v*v))) for v in cross_section]
        rings.append([(arc[0][0], y, 0), *((x, y, z) for x, z in arc), (arc[-1][0], y, 0)])
    name, outer, inner = (('Ginger flesh', '#efa93d', '#ffcf5c') if ginger else
                          ('Garlic flesh', '#ffe4ac', '#fff6db'))
    body = sections(name, rings, outer, piece, .021)
    body.data.materials.append(mat(inner))
    for face in body.data.polygons:
        if face.index < 2 or (face.index-2) % 6 in (0, 4):
            face.material_index = 1
    return piece


def matchstick(parent, length, *, carrot, material=None):
    name, color = ('Carrot stick', '#fa701d') if carrot else ('Radish stick', '#fffce1')
    stick = box(name, (0, 0, .155), (length, STICK_WIDTH-.012, .31), material or color, .052, parent)
    if not material:
        stick.data.materials.append(mat('#ffad46' if carrot else '#dcf0ad'))
        for face in stick.data.polygons:
            if face.normal.x > .9:
                face.material_index = 1
    return stick


def scallion(parent, index, *, material=None):
    """A trimmed white shank, turning into two open leaves at the green end."""
    colors = ('#faf5d8', '#e3eca7', '#a8d462', '#71b740', '#419336', '#297541')
    radii = (.72, .59, .54, .52, .47, .43, .37)
    a, b = radii[index:index+2]
    h = SCALLION_LENGTH/2-.012
    shoots = 2 if index >= 3 else 1
    for side in range(shoots):
        r, s = a/shoots, b/shoots
        profile = [(r-.025, -h), (r, .033-h), (s, h-.033), (s-.026, h)]
        if shoots == 1:
            profile += [(0, h), (0, -h), (r-.025, -h)]
        else:
            profile += [(s-.09, h), (r-.09, -h), (r-.025, -h)]
        stem = lathe('Green onion', profile, material or colors[index], parent=parent, n=24)
        # Mount the turned cross section along Y, lower tangent on the board.
        for v in stem.data.vertices:
            x, y, z = v.co
            radius = r+(s-r)*(.5+z/(2*h))
            dx = (side-.5)*(2*radius+.045+.11*max(0, index-3+.5+z/(2*h)))
            v.co = x+dx if shoots == 2 else x, z, radius-y
        stem.data.materials.append(mat('#fffacf' if not index else '#d5ef84'))
        for face in stem.data.polygons:
            if face.index < 24 or 48 <= face.index < 96 or face.index >= (96 if shoots == 1 else 120):
                face.material_index = 1
    if index == 0:
        # Narrow root scar in the centre of each trimmed white bulb.
        lathe('Root scar', [(0, 0), (.33, 0), (.31, .035), (0, .045)], '#d8b27a',
              (0, -h, a), parent, 24).rotation_euler.x = pi/2
