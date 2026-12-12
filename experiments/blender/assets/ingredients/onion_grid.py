"""A grid of small, flat-bottomed dice that assemble into two onion halves."""

from math import sqrt

import bmesh

from assets.ingredients.peels import ONION_R
from core.materials import mat
from core.primitives import finish

COUNT = 6
PITCH = 2*ONION_R/COUNT
LAYER = 1.56


def onion_grid(half):
    # Sample the boundary on a common lattice, so adjoining faces match
    # even at the tapered ends. The second layer can fall off the first.
    for i in range(COUNT):
        y = (i+.5-COUNT/2)*PITCH
        for j in range(COUNT):
            x = (j+.5-COUNT/2)*PITCH
            surface = []
            for k in range(5):
                dx = (k-2)*(PITCH-.014)/4
                for l in range(5):
                    dy = (l-2)*(PITCH-.014)/4
                    h = ONION_R**2-(x+dx)**2-(y+dy)**2
                    if h > 0:
                        surface.append((dx, dy, sqrt(h)))
            for layer in (0, 1):
                base = layer*LAYER
                verts = [(a, b, d) for a, b, z in surface if z > base
                         for d in (0, z-base if layer else min(z, LAYER-.014))]
                if not verts:
                    continue
                bm = bmesh.new()
                bmesh.ops.convex_hull(bm, input=[bm.verts.new(p) for p in verts])
                bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
                bm.normal_update()
                piece = finish('Sweet onion dice', bm, '#f6f7e9', (x, y, base), half, .04)
                piece['body'] = piece.name
                piece.data.materials.append(mat('#fbefca'))
                for face in piece.data.polygons:
                    if .001 < face.normal.z < .999:
                        face.material_index = 1
                yield i, j, layer, piece
