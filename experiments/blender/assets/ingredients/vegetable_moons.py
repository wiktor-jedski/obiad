"""Crosscuts through a longitudinally split mushroom or striped courgette."""

from math import cos, pi, sin

import bmesh
import bpy

from assets.ingredients.board_cuts import mushroom_section
from assets.ingredients.courgette import HALF, LENGTH, R
from core.materials import mat
from core.primitives import sections

COUNT = 12
PITCH = LENGTH/COUNT


def split_mushroom(index, side, parent=None, *, flesh='#ffe6bc', skin='#ad6035'):
    """Keep the cut profile, stem and paired gill marks of the board slices."""
    piece, low = mushroom_section((0, 0, 0), index)
    piece.parent = parent
    for part in piece.children:
        if part.type == 'CURVE':
            if part.data.splines[0].points[0].co.x*side < 0:
                bpy.data.objects.remove(part, do_unlink=True)
            continue
        cap = part.name.startswith('Chestnut cap')
        part.data.materials[0] = mat(skin if cap else flesh)
        if cap:
            part.data.materials[1] = mat(flesh)
        bm = bmesh.new()
        bm.from_mesh(part.data)
        split = bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces],
                                       plane_co=(0, 0, 0), plane_no=(side, 0, 0),
                                       clear_inner=True, dist=.0001)
        edges = [e for e in split['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
        for face in bmesh.ops.holes_fill(bm, edges=edges)['faces']:
            face.material_index = int(cap)
        bm.to_mesh(part.data)
        bm.free()
    return piece, low


def _radius(y):
    start = (-HALF, 2.24)
    for end in ((HALF-13, 2.31), (HALF-8, R), (HALF-5, R), (HALF, 2.37)):
        x, r = start
        if y <= end[0]:
            return r+(end[1]-r)*(y-x)/(end[0]-x)
        start = end
    return start[1]


def zucchini_moon(index, parent, *, flesh='#ecf3b2', skin='#295832'):
    """A half-round lying flat on the board, Y is the long axis of the fruit."""
    rings = []
    for dy in (-PITCH/2+.009, PITCH/2-.009):
        r = _radius((index+.5)*PITCH-HALF+dy)
        rings.append([(r*cos(i*pi/24), dy, r*sin(i*pi/24)) for i in range(25)])
    piece = sections('Zucchini half-moon', rings, flesh, parent, .032)
    piece.data.materials.append(mat(skin))
    piece.data.materials.append(mat('#648535'))
    for face in piece.data.polygons[2:-1]:
        face.material_index = 2 if face.index%6 == 3 else 1
        face.use_smooth = True
    return piece
