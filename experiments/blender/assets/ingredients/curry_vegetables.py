"""Loose green peas and diced sweet pepper for the curry skillet."""

from math import cos, sin

import bpy

from assets.ingredients.fried_rice import PEAS, pea
from assets.ingredients.red_pepper_dice import red_die
from core.materials import mat, tint
from core.primitives import mesh


def peas(parent, count, *, thaw):
    """Share the mesh for each shade, but animate each pea independently."""
    seeds = []
    frost = ('#c7e08b', '#a8d573', '#91cb65')
    for i in range(count):
        if i < len(PEAS):
            seed = pea(parent, (0, 0, 0), i)
            seed['rolls'] = True
            if thaw:
                seed.active_material = tint(PEAS[i], [(35, frost[i]), (93, PEAS[i])])
        else:
            seed = linked(seeds[i%len(PEAS)], parent)
        seeds.append(seed)
    return seeds


def peppers(*, fry):
    colors = [tint(b, [(32, a), (89, b)]) if fry else b
              for a, b in (('#ed572f', '#dc3516'), ('#bf2317', '#981c12'))]
    piece = red_die(None, (0, 0, 0))
    offsets = [(x, y, .31*sin(6*x+y)) for x in (-.48, .48) for y in (-.44, .44)]
    verts, faces = [], []
    for dx, dy, a in offsets:
        start = len(verts)
        c, s = cos(a), sin(a)
        verts.extend((x*c-y*s+dx, y*c+x*s+dy, z) for x, y, z in (v.co for v in piece.data.vertices))
        faces.extend(tuple(start+i for i in p.vertices) for p in piece.data.polygons)
    parcel = mesh('Sweet pepper dice', verts, faces, colors[0], bevel=.045, smooth=True)
    parcel.data.materials.append(mat(colors[1]))
    polys = piece.data.polygons
    for p in parcel.data.polygons:
        p.material_index = polys[p.index%len(polys)].material_index
    source = piece.data
    bpy.data.objects.remove(piece, do_unlink=True)
    bpy.data.meshes.remove(source)
    return parcel


def linked(template, parent):
    piece = template.copy()
    piece.parent = parent
    bpy.context.scene.collection.objects.link(piece)
    return piece
