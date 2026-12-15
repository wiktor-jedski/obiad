"""Fine sections of split green peppers, shallot bulbs and 1 cm chilli and scallion cuts."""

from math import cos, pi, sin, sqrt

from assets.ingredients.aromatic_cuts import MINCE_PITCH, SCALLION_LENGTH, scallion
from assets.ingredients.chile_rings import PITCH, RADII, chile_ring
from core.materials import mat
from core.primitives import group, sections, tube

SHALLOT_WIDTH = .47
SHALLOT_SLICES = 12


def shallot(i):
    piece = group('Shallot slice')
    rings = []
    for k in range(5):
        u = (i+.018+.964*k/4)/SHALLOT_SLICES
        r = 1.99*sqrt(1-(2*u-1)**2)*(1.26-.6*u)
        y = (.964*k/4-.482)*SHALLOT_WIDTH
        rings.append([(r*cos(a*pi/16), y, .94*r*(1+sin(a*pi/16))) for a in range(32)])
    body = sections('Shallot skin', rings, '#b34b78', piece, .032)
    body.data.materials.append(mat('#ffdfef'))
    for face in body.data.polygons[:2]:
        face.material_index = 1
    for k in (.29, .56, .8):
        tube('Shallot ring', [(x*k, y+.014, z*k+(1-k)*rings[0][0][2])
                              for x, y, z in [*rings[0], rings[0][0]]], .034, '#b6638d', piece)
    return piece


def split_jalapeno(i, j):
    """One pepper half, flesh side down, scored lengthwise into four strips."""
    piece = group('Chopped jalapeño')
    rings = []
    for k in range(4):
        t = .015+.97*k/3
        r = RADII[i]*(1-t)+RADII[i+1]*t
        y = (t-.5)*MINCE_PITCH
        u = [(.5*(j+s/5)-1) for s in range(6)]
        arc = [(r*x, y, .1+r*sqrt(1-x*x)) for x in u]
        rings.append([(r*u[0], y, 0), *arc, (r*u[-1], y, 0)])
    pod = sections('Jalapeño skin', rings, '#168048', piece, .013)
    pod.data.materials.append(mat('#95cf50'))
    for poly in pod.data.polygons:
        if poly.index < 2 or (poly.index-2)%8 in (0, 6, 7):
            poly.material_index = 1
    return piece


def red_chilli(i):
    """Shorter 1 cm cuts, with the same pith and seeds as the green chile."""
    ring = chile_ring(i)
    for part in ring.children:
        if part.name.startswith('Jalapeño skin'):
            part.name = 'Red chilli'
            for k, color in enumerate(('#d42815', '#ff9771', '#fd5a2a')):
                part.data.materials[k] = mat(color)
            for v in part.data.vertices:
                v.co.y *= (1-.024)/(PITCH-.024)
        else:
            part.location.y /= PITCH
    return ring


def scallion_cut(i):
    """Trim the shank into centimetre cuts, keeping the root scar on the first."""
    piece = group('Scallion section')
    scallion(piece, min(5, (i+1)//2))
    for part in piece.children:
        if part.name.startswith('Root scar'):
            part.location.y = -.488
            continue
        for v in part.data.vertices:
            v.co.y *= .976/(SCALLION_LENGTH-.024)
    return piece
