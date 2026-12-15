"""Lobed red kuri squash, axis Z. Matched end cuts and a hollow seed chamber."""

from math import cos, pi, sin, tau
from random import Random

import bmesh

from core.materials import mat
from core.primitives import ball, group, sections, tube

SKIN = '#e64518'
FLESH = '#ffae35'
FLAW = 6.36
BASE, NECK = -5., 5.3
# Height, radius from the blossom to the stem. The shoulder narrows toward the neck.
SIDE = [(BASE, 3.8), (-4.65, 4.68), (-3.81, 5.69), (-2.67, 6.44), (-1.52, 6.81),
        (-.6, 6.88), (.52, 6.73), (1.66, 6.31), (2.79, 5.68), (3.86, 4.61),
        (4.72, 3.48), (NECK, 2.71)]
PIT = [(3.68*cos(pi*i/20)-.38, max(.002, 4.21*sin(pi*i/20))) for i in range(21)]


def _surface(name, profile, parent, start=0, stop=tau, layers=96):
    rings = []
    for i in range(layers+1):
        a = start+(stop-start)*i/layers
        rib = 1-.042*(.5+.5*cos(12*a))**4+.007*sin(5*a)
        rings.append([(r*rib*cos(a), r*rib*sin(a), z) for z, r in profile])
    obj = sections(name, rings, FLESH, parent)
    for color in (SKIN, '#ef5117', '#cc3814', '#fa7421', '#ed821a'):
        obj.data.materials.append(mat(color))
    for p in obj.data.polygons:
        if p.index < 2:
            continue
        lane, strip = divmod(p.index-2, len(profile))
        if strip < len(SIDE)-1:
            p.use_smooth = True
            p.material_index = (3, 1, 1, 2, 2, 1, 1, 3)[lane % 8]
            if (lane*17+strip*31) % 79 < 3:
                p.material_index = 4
        elif len(SIDE) < strip < len(profile)-2:
            p.material_index = 5
            p.use_smooth = True
    return obj


def _plane(obj, keep_chip):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    result = bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], dist=1e-5,
                                   plane_co=(0, FLAW, 0), plane_no=(0, 1, 0),
                                   clear_inner=keep_chip, clear_outer=not keep_chip)
    cut = [e for e in result['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
    for face in bmesh.ops.holes_fill(bm, edges=cut)['faces']:
        face.material_index = 0
        face.smooth = False
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    bm.to_mesh(obj.data)
    bm.free()


def shell(side, parent=None):
    """The two faces meet at Y=0, each with a real concave interior."""
    half = group('Squash half', parent=parent)
    profile = [*SIDE, (NECK, .002), *PIT, (BASE, .002)]
    rind = _surface('Hokkaido rind', profile, half, 0, side*pi, 48)
    if side > 0:
        _plane(rind, False)
    return half


def whole():
    root = group('Hokkaido')
    for side in (-1, 1):
        shell(side, root)
    chip = group('Damaged patch', parent=root)
    obj = _surface('Skin shaving', [*SIDE, (NECK, .002), (BASE, .002)], chip, 0, pi, 48)
    _plane(obj, True)
    for x, z, r in ((-.23, -.8, .64), (.16, -1.17, .41), (.47, -.58, .22)):
        ball('Scuffed skin', (x, 6.69, z), (r, .16, r*.8), '#76391c', chip)
    ends = []
    for tip, cap in ((False, [SIDE[0], (-5.47, 2.12), (-5.59, 1.09), (-5.39, .002)]),
                     (True, [SIDE[-1], (5.97, 2.01), (6.19, 1.39), (6.12, .002)])):
        end = group('Stem end' if tip else 'Blossom end', parent=root)
        ends.append(end)
        shape = _surface('Pumpkin end', [*cap, (cap[0][0], .002)], end)
        for p in shape.data.polygons:
            if p.index < 2 or (p.index-2) % 5 >= 3:
                p.material_index = 0
                p.use_smooth = False
        if tip:
            sections('Cork stem', [[(dx+r*cos(i*tau/10), r*sin(i*tau/10), z) for i in range(10)]
                     for z, r, dx in ((5.94, 1.47, 0), (6.55, .81, 0), (7.2, .61, .19),
                                      (8.34, .68, .64))], '#7a7437', end, .074)
            for i in range(5):
                a = i*tau/5
                tube('Stem rib', [(dx+r*cos(a), r*sin(a), z) for z, r, dx in
                     ((5.94, 1.46, 0), (6.55, .8, 0), (7.2, .61, .19), (8.31, .62, .64))],
                     .078, '#ae9b56', end)
        else:
            ball('Blossom scar', (0, 0, -5.45), (.68, .68, .17), '#855229', end)
    return root, ends, chip


def pulp(side):
    """Clump of seeds held together by stringy pith; open side is local +Z."""
    root = group('Seed clump')
    root['role'] = 'soft'
    rng = Random(158+side)
    ball('Stringy core', (0, 0, -1.25), (3.47, 2.98, 1.25), '#e78217', root)
    for i in range(20):
        a = i*2.4
        r = (i+.4)**.5*.71
        x, y = r*cos(a), .86*r*sin(a)
        z = -.07-.26*(r/3)**2
        tube('Squash fibre', [(x+.63*cos(a+t*.71), y+.51*sin(a+t*.79), z-.28+.21*sin(t))
                               for t in range(8)], .089, '#ffb52e', root)
        ball('Pumpkin seed', (x, y, z), (.54, .29, .118), rng.choice(('#fff0c1', '#ffe4a0')),
             root, (.14, -.14, a+rng.random()))
    return root


DIE = 2.31


def squash_cube(index, flesh=FLESH, skin=SKIN, *, skin_face=0):
    """Skin-on cube. Its origin lies at the centre of its flat base."""
    w = DIE/2
    drift = .069*sin(index*18.6)
    rings = [[(x*s+drift*i, y*s, z) for x, y in ((-w, -w), (w, -w), (w, w), (-w, w))]
             for i, (z, s) in enumerate(((0, 1), (DIE, .955)))]
    obj = sections('Skin-on pumpkin', rings, flesh, None, .096)
    obj.data.materials.append(mat(skin))
    obj.data.polygons[1+skin_face].material_index = 1
    obj['body'] = obj.name
    return obj
