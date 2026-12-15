"""Beef fillet, longitudinal seam trimmings and cross-grain strips, in cm."""

from math import cos, sin

from core.materials import mat
from core.primitives import group, sections, tube

RAW = '#b73338'
SEARED = '#b36840'
SEAM = -2.7
TOP = 5.6


def fillet(parent=None, loc=(0, 0, 0)):
    root = group('Beef fillet', loc, parent)
    root['body'] = root.name
    rims = []
    for i in range(39):
        x = i*.5-9.5
        neck = .78*(x/9.5)**8
        h = TOP-neck+.12*sin(x*.93)
        back = 2.9-neck+.24*cos(x*.62)
        rim = [(-1.65, 0), (1.55, 0), (back-.22, .86), (back, h*.53),
               (back-.44, h-.56), (1.44, h-.09), (.54, h), (-.71, h-.07),
               (-1.84, h-.37), (SEAM, h-1.11), (SEAM, .8)]
        rims.append([(x, y, z) for y, z in rim])
    beef = sections('Tenderloin', rims, RAW, root, .18)
    beef.data.materials.append(mat('#df5250'))
    for face in beef.data.polygons[:2]:
        face.material_index = 1
    for j in range(5):
        start = 2+j*4
        strand = [(a[0], a[1]+.085*sin(a[0]+j), a[2]-.055)
                  for ring in rims[start:start+16] for a in [ring[5+j%4]]]
        tube('Lengthwise grain', strand, .085, '#e88172', root)
    return root


def trimmings(parent=None, loc=(0, 0, 0)):
    root = group('Trimmings', loc, parent)
    root['body'] = root.name
    rims = []
    for i in range(29):
        x = i*.5-7
        h = 4.18-.53*(x/7)**4+.16*sin(.77*x)
        depth = .73+.21*sin(x)-.3*(x/7)**4
        rim = [(0, .8), (-.43*depth, 1.03), (-depth, 2.34),
               (-.86*depth, h-.51), (-.34*depth, h), (0, h+.014)]
        rims.append([(x, SEAM+y, z) for y, z in rim])
    fat = sections('Fat seam', rims, '#ffeac5', root, .09)
    fat.data.materials.append(mat('#e1d3cb'))
    for face in fat.data.polygons[2:]:
        if (face.index-2) % 6 in (1, 2):
            face.material_index = 1
    for i in (0, 9, 15):
        tube('Silverskin', [ring[3] for ring in rims[i:i+13]], .087, '#faf1ea', root)
    return root


def strip(index, color=SEARED, parent=None, *, board_cut=False):
    """The long dimension spans the grain. Flat heel for contact on a hot pan."""
    rims = []
    for j in range(9):
        x = (j-4)*.625
        taper = .12*(x/2.5)**6
        y = 0 if board_cut else .13*sin(index+1.6*x)
        d = .499 if board_cut else .465-taper+.03*cos(index+x)
        h = 1.24-taper+.075*sin(.94*index+1.91*x)
        rim = [(-d+.08, 0), (d-.05, 0), (d, .17), (d, h-.15),
               (d-.13, h), (-d+.11, h-.04), (-d, h-.15), (-d, .11)]
        rims.append([(x, y+dy, z) for dy, z in rim])
    meat = sections('Beef strip', rims, color, parent, .04 if board_cut else .08)
    if board_cut:
        meat.data.materials.append(mat('#da5254'))
        for face in meat.data.polygons[2:]:
            if (face.index-2) % 8 in (2, 6):
                face.material_index = 1
    return meat
