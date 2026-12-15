"""Softened butter pressed under a fork, carrying pieces of fresh herbs."""

from math import cos, sin, sqrt

from core.motion import ease, key
from core.primitives import ball, box, group


def compound(parent, pos, *, mash=False):
    root = group('Herb butter', pos, parent)
    root['role'] = 'soft'
    pat = ball('Soft butter', (0, 0, 0), (1, 1, 1), '#ffdf76', root)
    for p in pat.data.vertices:
        x, y, z = p.co
        p.co = 2.71*x, 2.28*y, (.91-.12*cos(8.7*y*2.28)+.05*sin(11*x))*(z+1)
    if mash:
        pat.shape_key_add(name='Spread')
        blob = pat.shape_key_add(name='Softened')
        for p in blob.data:
            x, y, z = p.co
            p.co = .65*x, .61*y, z*1.52
        for f, amount in ((1, 1), (23, 1), (35, .63), (55, .28), (77, 0)):
            blob.value = amount
            blob.keyframe_insert('value', frame=f)
        key(pat, 1, (0, 3.5, 6))
        key(pat, 17, (0, 0, .87))
        key(pat, 35, (0, 0, 0))
    for i in range(44):
        a, r = i*2.4, .94*sqrt(i/44)
        x, y = 2.71*r*cos(a), 2.28*r*sin(a)
        z = (.91-.12*cos(8.7*y)+.05*sin(11*x/2.71))*(1+sqrt(1-r*r))
        piece = box('Fresh herb fleck', (x, y, z), (.48, .29, .13),
                    ('#357e23', '#529733', '#2b621c')[i%3], .05, root, (0, 0, a))
        if mash:
            for f in range(2, 79, 2):
                drop = ease(f, 6+i%7, 18+i%7)
                press = ease(f, 25, 77)
                key(piece, f, (x*(.58+.42*press), y*(.57+.43*press),
                               z*(1.55-.55*press)+.9*(1-ease(f, 17, 35))+6*(1-drop)))
    return root
