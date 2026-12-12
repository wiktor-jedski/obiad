"""Boneless chicken tikka, already grilled, with a toasted spice crust and charred edges."""

from math import copysign, cos, sin, tau
from random import Random

from core.materials import mat
from core.primitives import sections

CRUST = ('#d5551c', '#d86420', '#c34315', '#cd4712')


def chicken_tikka(parent, index):
    rng = Random(496+index)
    width, length = rng.uniform(1.48, 1.65), rng.uniform(1.39, 1.56)
    height = rng.uniform(3.21, 3.9)
    outline = []
    for i in range(16):
        a = i*tau/16+.07*sin(index)
        x = copysign(abs(cos(a))**.61, cos(a))
        y = copysign(abs(sin(a))**.72, sin(a))
        outline.append((width*x*rng.uniform(.85, 1.03), length*y*rng.uniform(.91, 1.05)))
    rings = []
    for size, level, rough in ((.7, 0, 0), (.99, .15, .12), (1, .61, .13), (.91, .87, .1), (.6, 1, .04)):
        rings.append([(x*size+.09*level, y*size-.08*level, height*(level+rng.uniform(-rough, rough)))
                      for x, y in outline])
    piece = sections('Grilled chicken tikka', rings, CRUST[index%4], parent)
    piece['body'] = piece.name
    piece.data.shade_smooth()
    piece.data.materials.append(mat('#782408'))
    piece.data.materials.append(mat('#482214'))
    piece.data.materials.append(mat('#ffad59'))
    for face in piece.data.polygons:
        row, side = divmod(face.index-2, len(outline))
        if row >= 2 and (side+index)%7 in (1, 2):
            face.material_index = rng.choice((1, 2))
        elif row == 1 and (side+3*index)%16 in (2, 3, 4):
            face.material_index = 3
    return piece
