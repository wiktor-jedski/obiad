"""Bone-in loin, layered belly and smoked links. Whole cuts run along X, bases at Z = 0."""

from math import cos, sin, sqrt, tau

import bpy

from assets.ingredients.ribs import BONE
from core.materials import linear, mat
from core.primitives import ball, group, sections

BONE_LINE = -2.26
LOIN_PITCH = .72
LOIN_COUNT = 8
LINK_COUNT = 14
LINK_PITCH = 12/LINK_COUNT
LINK_RADIUS = 2.4
BELLY_COUNT = 12


def rib_bone(parent=None):
    bone = group('Chop bone', parent=parent)
    # A tapered shaft between the flared joint and the rib tip. The straight
    # back of the shaft is the plane the cook draws the blade along.
    rings = []
    profile = [(-4.45, .59, .31, 1.57), (-4.2, 1.1, 0, 1.97), (-3.65, 1.24, 0, 2.03),
               (-3.1, 1.13, .17, 1.91), (-2.51, .79, .33, 1.49), (-.6, .62, .53, 1.41),
               (1.7, .56, .48, 1.38), (3.02, .72, .29, 1.55), (3.53, .91, 0, 1.7),
               (3.97, .81, 0, 1.56), (4.21, .53, .21, 1.24)]
    for x, depth, low, high in profile:
        rings.append([(x, BONE_LINE-depth*(1-cos(tau*i/20))*.5,
                       low+(high-low)*(1+sin(tau*i/20))*.5) for i in range(20)])
    sections('Rib bone', rings, BONE, bone, .067)
    ball('Joint', (-3.69, -2.88, 1.74), (.71, .59, .37), '#ffeac5', bone)
    ball('Marrow', (-3.69, -2.88, 2.055), (.45, .36, .094), '#ba7e5d', bone)
    return bone


def _loin(root, start, count, cooked):
    meat = '#c58462' if cooked else '#db605a'
    fat = '#ffe0ad' if cooked else '#fff2d6'
    sliced = count == 1
    rims = []
    for i in range(count*4+1):
        y = (i/4-count/2)*LOIN_PITCH
        u = (start+i/4)/LOIN_COUNT
        left = -4.46 + .74*(1-u)**5 + 2.71*u**5
        right = 4.52 - .8*(1-u)**3 - 3.48*u**6
        seam = left + .23*(right-left) + .21*sin(10*u)
        z = 2.08 - .37*u**6 + .065*sin(8*u)
        rim = [(left+.24, 0), (right-.35, 0), (right-.05, .27), (right, z-.47),
               (right-.21, z-.11), (right-.62, z), (right-1., z-.04), (seam+.2, z),
               (seam, z-.035), (left+.55, z-.11), (left+.15, z-.31), (left, z-.68), (left, .36)]
        rims.append([(x, y if sliced else y+.62, h) for x, h in rim])
    loin = sections('Loin slice' if sliced else 'Loin', rims, meat, root, .038 if sliced else .12)
    loin.data.materials.append(mat(fat))
    loin.data.materials.append(mat('#ecaf8b' if cooked else '#f99287'))
    for face in loin.data.polygons:
        if face.index < 2:
            inside = start > 0 if face.index == 0 else start+count < LOIN_COUNT
            face.material_index = 2 if inside else 0
        elif (face.index-2) % len(rims[0]) in (1, 2, 3, 4, 7):
            face.material_index = 1
    if sliced and start:
        # A fine curved fat seam follows the marbling on the cooked surface.
        front = rims[0]
        x, y, z = front[8]
        seam = [(x, z), (x+.26, z), (x+.45, z*.56), (x+.24, .38), (x+.27, z*.62)]
        sections('Loin marbling', [[(xx, dy, zz) for xx, zz in seam] for dy in (y-.01, y+.014)],
                 fat, root, .009)


def chop(parent=None, cooked=True, *, bone=True):
    root = group('Pork chop', parent=parent)
    root['body'] = root.name
    _loin(root, 0, LOIN_COUNT, cooked)
    if bone:
        rib_bone(root)
    return root


def chop_slice(parent=None, *, index=3):
    piece = group('Thin pork', parent=parent)
    _loin(piece, index, 1, True)
    return piece


def _belly(parent, start, end, cooked):
    whole = start == 0 and end == 9.6
    piece = group('Pork belly' if whole else 'Streaky slice', parent=parent)
    if whole:
        piece['body'] = piece.name
    meat, fat = ('#b9644b', '#ffe1b3') if cooked else ('#ce4746', '#fff0d6')
    # The grain and fat seams continue across both faces of every cut.
    count = 24 if whole else 2
    for k, color in enumerate((meat, fat, meat, fat, '#974329')):
        rings = []
        for j in range(count+1):
            y = start+(end-start)*j/count
            dy = y-(start+end)/2
            band = []
            for i in range(7):
                x = (i-3)*2.05/3
                wave = .115*sin(1.7*x+.84*y)+.059*cos(1.67*y-x)
                levels = (0, .61+wave, 1.06+wave, 1.82-wave, 2.36-.47*wave, 2.52-.21*wave)
                band.append([(dy, -x, z) if whole else (x, dy, z) for z in levels[k:k+2]])
            rings.append([pair[0] for pair in band] + [pair[1] for pair in reversed(band)])
        sections('Belly pork' if whole else 'Belly slice', rings, color, piece, .044 if whole else .022)
    return piece


def belly(parent=None, cooked=True):
    return _belly(parent, 0, 9.6, cooked)


def belly_slice(parent=None, *, start=0, end=.8):
    return _belly(parent, start, end, True)


def _sausage_filling():
    name = 'Minced pork and fat'
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    material = mat('#ed9276').copy()
    material.name = name
    nodes, links = material.node_tree.nodes, material.node_tree.links
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 2.85
    noise.inputs['Detail'].default_value = 1.3
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Object'], noise.inputs['Vector'])
    ramp = nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.interpolation = 'CONSTANT'
    tones = ramp.color_ramp.elements
    tones[0].color = linear('#ab4534')
    tones[1].position, tones[1].color = .615, linear('#ffdeb5')
    tones.new(.38).color = linear('#eb8564')
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    links.new(ramp.outputs['Color'], nodes['Principled BSDF'].inputs['Base Color'])
    return material


def link_radius(y):
    d = max(0., abs(y)-(6-LINK_RADIUS))
    return sqrt(max(0., LINK_RADIUS**2-d*d))


def _link(root, start, end, *, flat=False):
    whole = start == -6 and end == 6
    count = 48 if whole else 6
    rims = []
    for j in range(count+1):
        y = start+(end-start)*j/count
        dy = y-(start+end)/2
        r = max(.22, link_radius(y))
        ring = []
        for i in range(40):
            x, z = r*cos(tau*i/40), r*sin(tau*i/40)
            if whole:
                ring.append((dy, -x, LINK_RADIUS+z))
            elif flat:
                ring.append((x, z, y-start))
            else:
                ring.append((x, dy, LINK_RADIUS+z))
        rims.append(ring)
    skin = sections('Sausage casing' if whole else 'Smoked coin', rims, '#a53821', root, .035)
    if not whole:
        skin.data.materials.append(_sausage_filling())
        front, back = skin.data.polygons[:2]
        if start > -6:
            front.material_index = 1
        if end < 6:
            back.material_index = 1


def sausage(parent=None):
    root = group('Smoked sausage', parent=parent)
    root['body'] = root.name
    _link(root, -6, 6)
    return root


def sausage_slice(parent=None, *, index=None):
    """Flat garnish coin, or one upright section of a link on the board."""
    piece = group('Smoked sausage slice', parent=parent)
    if index is None:
        _link(piece, 0, LINK_PITCH, flat=True)
    else:
        _link(piece, index*LINK_PITCH-6, (index+1)*LINK_PITCH-6)
    return piece
