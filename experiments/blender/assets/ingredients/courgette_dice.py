"""Green striped quarter-cylinders cut from the same courgette as the board prep."""

from math import cos, pi, sin

from assets.ingredients.courgette import LENGTH, R
from core.materials import mat, tint
from core.primitives import sections

PITCH = LENGTH/8


def quarter(parent=None, *, side=1, cooked=False, simmer=None):
    radius = R-.08
    section = [(0, 0), *((radius*cos(i*pi/20), radius*sin(i*pi/20)) for i in range(11))]
    rings = [[(side*(x-radius/2), y, z) for x, z in section] for y in (.006-PITCH/2, PITCH/2-.006)]
    colors = ('#d6dc78', '#495e21', '#77802e') if cooked else ('#ecf3b2', '#295832', '#477632')
    flesh, skin, stripe = colors if simmer is None else simmer
    piece = sections('Zucchini dice', rings, flesh, parent, .071)
    piece.data.materials.append(mat(skin))
    piece.data.materials.append(mat(stripe))
    for i, face in enumerate(piece.data.polygons[3:-1]):
        face.material_index = 2 if i in (2, 8) else 1
        face.use_smooth = True
    piece['body'] = piece.name
    return piece


def soften(start, end):
    return [tint(finish, [(start, raw), (end, finish)]) for raw, finish in
            (('#ecf3b2', '#d6dc78'), ('#295832', '#495e21'), ('#477632', '#77802e'))]
