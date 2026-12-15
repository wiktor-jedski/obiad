"""Pickled flower buds with a seam of lighter green sepals."""

from math import cos, sin, tau

from assets.cookware.strainer import wire_height
from core.materials import mat, tint
from core.motion import scale_at
from core.primitives import ball, box, group, lathe
from effects.liquids import liquid


def bud(parent, loc, turn, color):
    root = group('Caper', loc, parent)
    root.rotation_euler.z = turn
    ball('Caper bud', (0, 0, .4), (.44, .47, .4), color, root)
    ball('Folded sepal', (.16, -.09, .58), (.3, .32, .195), '#9eae44', root, (.18, .46, .2))
    return root


def cut_bud(parent):
    half = lathe('Cut caper', [(0, 0), (.44, 0), (.43, .14), (.36, .29), (.23, .4), (0, .46)],
                 '#73832c', parent=parent, n=16)
    half.data.materials.append(mat('#bbcb64'))
    for face in half.data.polygons[:16]:
        face.material_index = 1
    return half


def salted_capers(basket):
    pile = group('Salted capers', parent=basket)
    pile['body'] = pile.name
    pile['inside'] = basket['wall']
    colors = [tint(a, [(9, a), (54, b)]) for a, b in
              (('#a4a756', '#799133'), ('#8b8c37', '#536c21'), ('#95a338', '#677d1d'))]
    for count, r, offset in ((1, 0, 0), (6, .96, 0), (12, 1.91, 0), (18, 2.87, 0),
                             (6, .74, .73), (11, 1.68, .73)):
        # Raise each bud to its lower tangent on the sloping wire cloth.
        slope = 2.6*wire_height(r)/r if r else 0
        z = wire_height(r)+offset+.055+(.4**2+(.47*slope)**2)**.5-.4
        for i in range(count):
            a = tau*i/count+offset
            root = bud(pile, (r*cos(a), r*sin(a), z), i*2.7, colors[(i+count)%3])
            if i%3:
                crystal = liquid(box('Brine crystal', (-.16, 0, .78), (.18, .22, .17),
                                     '#fffce4', .032, root, (a, .16, .6)))
                scale_at(crystal, 12+i, (1,)*3)
                scale_at(crystal, 35+i, (0,)*3)
