"""Short hollow cuts of fresh chives."""

from core.materials import mat
from core.primitives import lathe

PITCH = .54


def chive(lane):
    piece = lathe('Chive', [(.234, -.263), (.25, -.24), (.25, .24), (.234, .263),
                            (.14, .263), (.14, -.263), (.234, -.263)],
                  ('#37832e', '#519b29', '#276b26')[lane%3], n=12)
    piece.data.materials.append(mat('#abd657'))
    for face in piece.data.polygons:
        if face.index//12 in (3, 5):
            face.material_index = 1
    return piece
