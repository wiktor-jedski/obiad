"""Black olives with an open axial bore, removable stone and matching crosscuts."""

from core.materials import finish, mat
from core.primitives import lathe

# Radius and length along the pit. The cut faces expose the lighter flesh.
SKIN = [(.43, -1.02), (.52, -.988), (.7, -.8), (.83, -.57), (.89, -.34),
        (.91, -.03), (.88, .34), (.82, .58), (.68, .84), (.5, 1), (.43, 1.02)]
CUTS = (0, 4, 6, 10)


def olive(parent=None, section=None):
    start, stop = (0, len(SKIN)-1) if section is None else CUTS[section:section+2]
    skin = SKIN[start:stop+1]
    profile = [*skin, (.418, skin[-1][1]-.02), (.418, skin[0][1]+.02), skin[0]]
    fruit = lathe('Olive flesh', profile, finish('Olive sheen', '#281f30', .24), parent=parent, n=24)
    fruit.data.materials.append(mat('#694c44'))
    fruit.data.materials.append(mat('#443036'))
    for face in fruit.data.polygons:
        row = face.index//24
        if row == len(skin):
            face.material_index = 2
        elif row >= len(skin)-1:
            face.material_index = 1
    return fruit


def pit():
    stone = lathe('Olive stone', [(0, -1.01), (.14, -.89), (.31, -.61), (.39, -.22),
                                (.394, .23), (.32, .62), (.19, .9), (0, 1.01)], '#be8042', n=24)
    stone.data.materials.append(mat('#80502c'))
    for face in stone.data.polygons:
        if face.index%4 == 2:
            face.material_index = 1
    return stone
