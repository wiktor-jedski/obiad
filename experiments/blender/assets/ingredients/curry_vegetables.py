"""Small parcels of cut pepper or peas that break away together during pouring."""

from math import cos, sin

import bpy

from assets.ingredients.fried_rice import PEAS, pea
from assets.ingredients.red_pepper_dice import red_die
from core.materials import mat, tint
from core.primitives import mesh


def _parcel(piece, name, offsets, colors, stride):
    verts, faces = [], []
    for dx, dy, dz, a in offsets:
        start = len(verts)
        c, s = cos(a), sin(a)
        verts.extend((x*c-y*s+dx, y*c+x*s+dy, z+dz) for x, y, z in (v.co for v in piece.data.vertices))
        faces.extend(tuple(start+i for i in p.vertices) for p in piece.data.polygons)
    parcel = mesh(name, verts, faces, colors[0], bevel=.045 if stride == 2 else 0, smooth=True)
    for color in colors[1:]:
        parcel.data.materials.append(mat(color))
    polys = piece.data.polygons
    for p in parcel.data.polygons:
        idx, pos = divmod(p.index, len(polys))
        p.material_index = polys[pos].material_index if stride == 2 else idx%len(colors)
    source = piece.data
    bpy.data.objects.remove(piece, do_unlink=True)
    bpy.data.meshes.remove(source)
    return parcel


def peas(*, thaw):
    colors = [tint(b, [(35, a), (93, b)]) if thaw else b
              for a, b in zip(('#c7e08b', '#a8d573', '#91cb65'), PEAS, strict=True)]
    points = [(.89*cos(i*1.047), .89*sin(i*1.047), .43, 0) for i in range(6)]
    points.append((0, 0, .43, 0))
    points += [(.52*cos(i*2.094+.52), .52*sin(i*2.094+.52), 1.13, 0) for i in range(3)]
    return _parcel(pea(None, (0, 0, 0), 0), 'Green peas', points, colors, 1)


def peppers(*, fry):
    colors = [tint(b, [(32, a), (89, b)]) if fry else b
              for a, b in (('#ed572f', '#dc3516'), ('#bf2317', '#981c12'))]
    offsets = [(x, y, 0, .31*sin(6*x+y)) for x in (-.48, .48) for y in (-.44, .44)]
    return _parcel(red_die(None, (0, 0, 0)), 'Sweet pepper dice', offsets, colors, 2)


def linked(template, parent):
    piece = template.copy()
    piece.parent = parent
    bpy.context.scene.collection.objects.link(piece)
    return piece
