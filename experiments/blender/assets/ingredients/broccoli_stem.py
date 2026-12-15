"""Trimmed lengths of the broccoli trunk and the three forks above it."""

from math import tau

from assets.ingredients.peels import Root
from core.materials import mat
from core.primitives import group, sections

PITCH = 1.38
SKIN = ('#9ac654', '#68952f', '#b6d665')
FLESH = '#daee9d'
TRUNK = Root('broccoli stalk', 1.46, 3*PITCH, FLESH, SKIN, .13)
BRANCH = Root('broccoli branch', .94, 4*PITCH, FLESH, SKIN, .12)
FORK = Root('broccoli branch', .91, 3*PITCH, FLESH, SKIN, .11)
LENGTHS = (BRANCH, TRUNK, FORK, BRANCH)


def stem_piece(root, index, parent=None):
    """One crosscut from the thin end. Keep the taper and the flat cut faces."""
    piece = group('Cut stem', parent=parent)
    piece['body'] = piece.name
    rings = []
    for y in (-.49*PITCH, .49*PITCH):
        t = 1-((index+.5)*PITCH+y)/root.length
        ring = []
        for k in range(24):
            x, _, z = root.surface(t, tau*k/24)
            ring.append((x, y, z))
        rings.append(ring)
    stem = sections('Broccoli morsel', rings, FLESH, piece, .052)
    stem.data.materials.append(mat('#f0f8bf'))
    for face in stem.data.polygons[:2]:
        face.material_index = 1
    return piece
