"""Small squares of rolled egg pasta. The corners curl and the centres sag in water."""

from math import cos, sin
from random import Random

from core.materials import mat, tint
from core.primitives import mesh

GOLD = ('#ffe495', '#f8ca64', '#fff0b3')


def pasta_colors(boiling=False):
    if boiling:
        return [tint(b, [(49, a), (93, b)]) for a, b in zip(('#e8a633', '#f7be46', '#ffcf58'), GOLD)]
    return GOLD


def squares(parent, seed, *, count=7, palette=GOLD, boil_at=None):
    """One sliding fan: a stack of flat, dry sheets or the same sheets softened and folded."""
    rng = Random(1600+seed)
    verts, dry, faces = [], [], []
    for i in range(count):
        angle = rng.uniform(-.45, .45)+2.4*i
        x0, y0 = .84*cos(angle), .84*sin(angle)
        yaw = rng.uniform(0, 3.14)
        turn = rng.uniform(-.28, .28)
        bend = rng.uniform(.14, .35)
        base = len(verts)
        sheet = []
        for j in range(5):
            for k in range(5):
                x, y = (j-2)*.55, (k-2)*.55
                z = turn*x*y+bend*x*x+.04*sin(3*y+angle)
                u, v = x*cos(yaw)-y*sin(yaw), y*cos(yaw)+x*sin(yaw)
                sheet.append((x0+u, y0+v, z))
                if boil_at is not None:
                    dry.append((.83*u+.25*x0, .83*v+.25*y0, .082+.18*i))
                p = base+5*j+k
                if j and k:
                    faces.append((p-6, p-1, p, p-5))
        bottom = min(z for x, y, z in sheet)
        verts.extend((x, y, z-bottom+.105+.185*i) for x, y, z in sheet)
    piece = mesh('Pasta squares', dry or verts, faces, palette[0], parent=parent, smooth=True)
    piece['role'] = 'soft'
    for color in palette[1:]:
        piece.data.materials.append(mat(color))
    for face in piece.data.polygons:
        face.material_index = (face.index//16+seed)%3
    mod = piece.modifiers.new('Rolled thickness', 'SOLIDIFY')
    mod.thickness = .173
    mod.offset = 0
    edge = piece.modifiers.new('Softened edges', 'BEVEL')
    edge.width = .042
    edge.segments = 2
    if boil_at is not None:
        piece.shape_key_add(name='Uncooked')
        shape = piece.shape_key_add(name='Al dente')
        for vertex, position in zip(shape.data, verts):
            vertex.co = position
        shape.value = 0
        shape.keyframe_insert('value', frame=boil_at)
        shape.value = 1
        shape.keyframe_insert('value', frame=boil_at+27)
    return piece
