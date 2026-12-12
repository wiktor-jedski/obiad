"""Peeled potato and celeriac batons, cross-cut into dice."""

from math import copysign

import bmesh

from core.primitives import box, finish, group

PITCH = 1.8


def cube(parent=None, *, celeriac=False):
    name, color = ('Celeriac cube', '#f9f0cf') if celeriac else ('Potato cube', '#ffe4a0')
    piece = group('Root die', parent=parent)
    box(name, (0, 0, PITCH/2), (PITCH, PITCH, PITCH), color, .114, piece)
    return piece


def _outer_die(piece, row, col, layer, celeriac):
    """Round the exposed surfaces of the peeled root. Internal knife planes stay flat."""
    rows, layers = (3, 3) if celeriac else (4, 2)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=PITCH)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True)
    for v in bm.verts:
        x = v.co.x/PITCH+col-1.5
        y = v.co.y/PITCH+row-(rows-1)/2
        z = v.co.z/PITCH+layer+.5
        u, w, h = (x/2)**2, (y*2/rows)**2, (z/layers)**2
        depth = .34 if celeriac else .65
        v.co.x -= copysign(max(0., abs(x)-1)*depth*(w+h), x)
        v.co.y -= copysign(max(0., abs(y)-rows/2+1)*depth*(u+h), y)
        v.co.z -= max(0., z-layers+1)*depth*(u+w)
    if celeriac:
        # A slightly creamier outer slab keeps the stacked layers legible.
        color = ('#f6e8bd', '#fff6db', '#f9f0cf')[layer]
        finish('Celeriac cube', bm, color, (0, 0, PITCH/2), piece, .15)
    else:
        finish('Potato cube', bm, '#ffe4a0', (0, 0, PITCH/2), piece, .07)


def column(loc, row, col, *, celeriac=False):
    root = group('Stack of root dice', loc)
    height = 3 if celeriac else 2
    for layer in range(height):
        die = group('Root segment', (0, 0, layer*PITCH), root)
        if not celeriac:
            die['body'] = die.name
        _outer_die(die, row, col, layer, celeriac)
    return root, die
