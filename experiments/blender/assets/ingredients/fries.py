"""Hand-cut fries in two courses, with darker fried tips."""

from math import sin

from core.materials import mat
from core.primitives import group, sections


def fries(parent, loc):
    pile = group('Fries', loc, parent)
    pile['body'] = pile.name
    for i in range(10):
        length = 8.6+1.23*sin(2.4*i)
        rings = []
        for t in (0, .057, .46, .92, 1):
            width = .465+.033*sin(i*3+t*4)
            offset = .129*sin(i+t*6)
            rings.append([((t-.5)*length, offset+width*y, z) for y, z in
                          ((-.77, 0), (.75, 0), (1, .14), (.98, .83), (.78, .98),
                           (-.8, .98), (-.99, .82), (-1, .17))])
        fry = sections('Golden fry', rings, ('#ffbf3e', '#e89923', '#ffd05e')[i%3], pile, .071)
        fry.data.materials.append(mat('#c9731b'))
        for face in fry.data.polygons:
            if face.index < 2 or face.index%31 == 4:
                face.material_index = 1
        if i < 6:
            fry.location = (.55*sin(6*i), (i-2.5)*1.32, 0)
            fry.rotation_euler.z = .034*sin(3*i)
        else:
            fry.location = ((i-7.5)*1.86, .22*sin(i), .98)
            fry.rotation_euler.z = 1.15+.09*sin(i*2)
    return pile
