"""Separated, curling layers of sliced sweet onion, long axis along X."""

from math import cos, sin

from core.materials import mat, tint
from core.primitives import sections


def onion_strip(i, *, strips=True, cooking=None):
    length = (1.93 if strips else 2.38)+.42*sin(i*2.7)
    curl = (.39 if strips else .89)+.14*cos(3*i)
    width = .245+.038*sin(i)
    rings = []
    for j in range(13):
        u = j/6-1
        y = curl*(1-2*u*u)+.06*sin(6*u+i)
        z = .057*sin(i+5*u)
        w = width*(1-.23*u*u)
        rings.append([(u*length, y+dy*w, z+dz*.19) for dy, dz in
                      ((-1, -.8), (.91, -1), (1, .84), (-.78, 1))])
    colors = ('#d78228', '#bc5b18', '#e89336', '#ce6c24')
    gold = colors[i%4]
    edge = '#8d3b17'
    if cooking:
        start, end = cooking
        gold = tint(gold, [(start, '#fff8d7'), (end-14, '#f4c261'), (end, gold)])
        edge = tint(edge, [(start, '#d7c68b'), (end-14, '#db8729'), (end, edge)])
    piece = sections('Onion strip', rings, gold, None, .062)
    piece.data.materials.append(mat(edge))
    for face in piece.data.polygons:
        if face.index < 2 or (face.index-2)%4 == 1:
            face.material_index = 1
    return piece
