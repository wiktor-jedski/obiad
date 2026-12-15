"""Cleaned squid mantle and deveined prawns, portioned for the refrigerator."""

from math import cos, sin, tau

from assets.cookware.batter_bowl import FLOOR, batter_bowl
from assets.ingredients.crustaceans import RAW, prawn
from core.materials import mat
from core.primitives import box

PITCH = 2.16
HEIGHT = 2.42
IVORY = '#fff2ec'


def squid(color=IVORY, *, edge=False):
    die = box('Squid mantle', (0, 0, HEIGHT/2), (PITCH-.02, PITCH-.02, HEIGHT), color,
              .39 if edge else .13)
    if edge:
        die.data.materials.append(mat('#dfb5b3'))
        for face in die.data.polygons:
            if face.normal.x > .5:
                face.material_index = 1
    return die


def seafood_bowl(*, shrimp):
    bowl = batter_bowl()
    count = 18 if shrimp else 36
    for i in range(count):
        if shrimp:
            piece = prawn(RAW, '#9b8788')
            a = tau*(i%6)/6
            x, y = 4.65*cos(a), 4.65*sin(a)
            z = FLOOR+1.86*(i//6)
            piece.rotation_euler.z = a
        else:
            piece = squid(edge=i%4 == 3)
            r = 2 if i >= 32 else 4
            x, y = (i%r-(r-1)/2)*PITCH, ((i//r)%r-(r-1)/2)*PITCH
            z = FLOOR+HEIGHT*(i//16+.5)
        piece.parent = bowl
        piece['body'] = piece.name
        piece['inside'] = bowl['wall']
        piece.location = (x, y, z)
    return bowl
