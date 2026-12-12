"""Boiling potatoes. Use the same profile on the peeler, in the pot and at the cut."""

from math import tau

from assets.ingredients.peels import POTATO, Root
from core.materials import mat
from core.primitives import group, sections

BOILER = Root('potato', 2.4, 6.6, POTATO.flesh, POTATO.shades)


def potato(loc=(0, 0, 0), *, peeled=True, parent=None):
    if peeled:
        root = BOILER.peeled(0, 0)
        root.parent = parent
        root.location = loc
        return root
    root = group('Jacket potato', loc, parent)
    _flesh(root, 0)
    _flesh(root, 1)
    return root


def _flesh(root, side):
    rings = [[BOILER.surface(.002+.498*(side+i/16), j*tau/48) for j in range(48)] for i in range(17)]
    piece = sections('Potato skin', rings, BOILER.shades[0], root, .025)
    for color in (*BOILER.shades[1:], BOILER.flesh):
        piece.data.materials.append(mat(color))
    for p in piece.data.polygons:
        if p.index == 1-side:
            p.material_index = 3
        elif p.index >= 2:
            mark = (p.index*73+side*13) % 103
            p.material_index = 1 if mark < 3 else 2 if mark < 29 else 0


def half_potato(parent=None, loc=(0, 0, 0)):
    """Place the flat cut face at local y=0 facing the cook."""
    piece = group('Potato half', loc, parent)
    _flesh(piece, 0)
    return piece
