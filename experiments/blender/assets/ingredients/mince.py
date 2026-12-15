"""Irregular morsels of minced meat, with streaks of rendered fat."""

from random import Random

import bmesh
import bpy
from mathutils import Vector

from core.materials import mat, tint
from core.primitives import finish, link

RAW = ('#d8645e', '#e57e72', '#bd4f49', '#d6574d')
COOKED = ('#905235', '#ab6740', '#733b26', '#99552e')


def _morsel(i, color, fat):
    rng = Random(720+i)
    bm = bmesh.new()
    for j in range(5):
        center = Vector((0, 0, 0)) if not j else Vector((.45 if j & 1 else -.45,
                        .32 if j & 2 else -.32, rng.uniform(-.24, .24)))
        sphere = bmesh.ops.create_icosphere(bm, subdivisions=2 if not j else 1, radius=1)
        size = (.86, .65, .61) if not j else (.47, .38, .36)
        for v in sphere['verts']:
            v.co = center + Vector(a*b*rng.uniform(.78, 1.15) for a, b in zip(size, v.co))
            v.co.z = max(-.59, v.co.z)
        if j == 4 and i%3 == 0:
            for v in sphere['verts']:
                for face in v.link_faces:
                    face.material_index = 1
    piece = finish('Mince crumble', bm, color, (0, 0, 0), None, 0, True)
    piece.data.materials.append(fat)
    return piece


def crumble(parent, loc, i, *, cooked=True, brown=None):
    """One centred 1.8 × 1.4 × 1.2 cm piece. Optional (first,last) frames to brown."""
    variant = i % 16
    name = f'Ground meat {variant} {brown or cooked}'
    data = bpy.data.meshes.get(name)
    if data:
        piece = link('Mince crumble', data, loc, parent)
    else:
        def shade(raw, done):
            if brown is None:
                return mat(done if cooked else raw)
            start, end = brown
            return tint(raw, [(start, raw), ((start+end)/2, '#c38c70'), (end, done)])

        piece = _morsel(variant, shade(RAW[i%4], COOKED[i%4]), shade('#ffb298', '#bd8259'))
        piece.data.name = name
        piece.parent, piece.location = parent, loc
    piece['role'] = 'soft'
    piece['body'] = piece.name
    return piece
