"""A branching broccoli head. Each fork has two distinct flat-faced half stems."""

from math import cos, pi, sin, tau
from random import Random

import bmesh
import bpy
from mathutils import Vector

from core.materials import mat
from core.primitives import finish, group, link, sections

PITCH = 5.35
STEM = '#a3cf5b'


def stalk(parent):
    root = group('Broccoli stalk', parent=parent)
    root['body'] = root.name
    for side in (-1, 0, 1):
        rings = []
        for y, base, size in ((-4.1, 0, .84), (-2.8, .26, .95), (-1.1, .83, 1.02), (0, 1, .92)):
            rings.append([(side*PITCH*base+size*cos(i*tau/16), y,
                           1.51+size*sin(i*tau/16)) for i in range(16)])
        sections('Floret branch', rings, STEM, root, .08)
    rings = [[(r*cos(tau*i/20), y, 1.51+1.51*sin(tau*i/20)) for i in range(20)]
             for y, r in ((-7.5, 1.44), (-5, 1.56), (-3.38, 1.85))]
    sections('Broccoli trunk', rings, '#badd76', root, .12)
    return root


def _build(side, index, cooked):
    rng = Random(index+155)
    bm = bmesh.new()
    previous = None
    for y, x, r in ((0, 0, .92), (.93, .12, .75), (2.03, .59, .87), (3.4, .85, 1.07)):
        ring = [bm.verts.new((side*(.012+x+r*cos(a)), y, 1.51+r*sin(a)))
                for a in ((i-6)*pi/12 for i in range(13))]
        if previous:
            for i in range(len(ring)):
                bm.faces.new([ring[i-1], ring[i], previous[i], previous[i-1]])
        else:
            bm.faces.new(ring)
        previous = ring
    bm.faces.new(previous)

    def bud(center, radii, shade, detail=1):
        sphere = bmesh.ops.create_icosphere(bm, subdivisions=detail, radius=1)
        for v in sphere['verts']:
            x, y, z = (a*b for a, b in zip(v.co, radii))
            v.co = Vector((side*max(.016, min(2.61, center.x+x)), center.y+y, max(0, center.z+z)))
            for face in v.link_faces:
                face.material_index = shade

    for j in range(7):
        a = j*tau/6+.19
        reach = .75 if j else 0
        center = Vector((1.26+reach*cos(a), (3.8 if j else 4.52)+rng.uniform(-.17, .17),
                         1.45+1.14*reach*sin(a)))
        bud(center, (.72, .88, .81), 1+j%3, 2)
        for k in range(12):
            b = k*tau/12
            offset = Vector((.59*cos(b), rng.uniform(.26, .61), .71*sin(b)))
            bud(center+offset, (.21, .29, .24), rng.randint(1, 3))
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    obj = finish('Broccoli floret', bm, '#8dae4b' if cooked else STEM, (0, 0, 0), None, 0, True)
    shades = ('#386d21', '#4b8c2c', '#6ca43a') if cooked else ('#135f36', '#228244', '#449e40')
    for color in shades:
        obj.data.materials.append(mat(color))
    return obj


def floret(parent, side, index, *, cooked=False):
    """Origin on the cut stem, extends along +Y. Lateral offset from axis ~1.3 cm."""
    name = f'Broccoli {side} {index%6} {cooked}'
    data = bpy.data.meshes.get(name)
    if data:
        piece = link('Broccoli floret', data, (0, 0, 0), parent)
    else:
        piece = _build(side, index%6, cooked)
        piece.parent = parent
        piece.data.name = name
    piece['body'] = piece.name
    return piece


def head():
    plant = group('Broccoli')
    root = stalk(plant)
    pairs = []
    for i in range(3):
        fork = group('Broccoli fork', ((i-1)*PITCH, 0, 0), plant)
        halves = [floret(fork, side, 2*i+j) for j, side in enumerate((-1, 1))]
        pairs.append((fork, halves))
    return plant, root, pairs
