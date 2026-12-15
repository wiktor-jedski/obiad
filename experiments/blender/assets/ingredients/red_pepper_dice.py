"""Fine dice cut from the cleaned, red-skinned pepper walls."""

from assets.ingredients.aji import pepper_die
from core.materials import mat


def red_die(parent, loc):
    piece = pepper_die(parent, loc)
    piece.name = 'Sweet pepper dice'
    piece.data.materials[0] = mat('#ed572f')
    piece.data.materials[1] = mat('#bf2317')
    piece['body'] = piece.name
    return piece
