"""A 33 mm smoked link, split lengthwise and cut across into casing-backed dice."""

from math import cos, pi, sin

import bpy

from assets.ingredients.pork import _sausage_filling
from core.materials import linear, mat, tint
from core.primitives import sections

PITCH = 1.65


def _materials(cooked, browning):
    if not cooked and not browning:
        return _sausage_filling(), mat('#a53821')
    name = f'Toasted kielbasa {browning}'
    if name not in bpy.data.materials:
        meat = _sausage_filling().copy()
        meat.name = name
        ramp = next(n for n in meat.node_tree.nodes if n.type == 'VALTORGB')
        for stop, color in zip(ramp.color_ramp.elements, ('#8f3221', '#c95b33', '#ffbc77')):
            if browning:
                stop.keyframe_insert('color', frame=browning[0])
            stop.color = linear(color)
            if browning:
                stop.keyframe_insert('color', frame=browning[1])
        skin = tint('#78251c', [(browning[0], '#a53821'), (browning[1], '#78251c')]) if browning else mat('#78251c').copy()
        skin.name = name+' casing'
    return bpy.data.materials[name], bpy.data.materials[name+' casing']


def link_section(parent, *, half=False):
    radius = PITCH
    angles = range(17 if half else 32)
    rings = [[(x, radius*cos(i*pi/16), radius*sin(i*pi/16)) for i in angles]
             for x in (-2*PITCH, 2*PITCH)]
    obj = sections('Split kielbasa' if half else 'Kielbasa casing', rings, '#a53821', parent, .035)
    obj.data.materials.append(_sausage_filling())
    for face in obj.data.polygons:
        if face.index < 2 or (half and face.index == 18):
            face.material_index = 1
    return obj


def die(parent=None, *, cooked=False, browning=None, side=1):
    """One quarter round, flat side down. Mirror the cut face for the opposite baton."""
    meat, skin = _materials(cooked, browning)
    rim = [(0., 0.), *((cos(i*pi/16), sin(i*pi/16)) for i in range(9))]
    rings = [[(x, side*(y-.5)*PITCH, z*PITCH) for y, z in rim] for x in (-PITCH/2, PITCH/2)]
    obj = sections('Kielbasa dice', rings, meat, parent, .054)
    obj.data.materials.append(skin)
    for face in obj.data.polygons[3:-1]:
        face.material_index = 1
    return obj
