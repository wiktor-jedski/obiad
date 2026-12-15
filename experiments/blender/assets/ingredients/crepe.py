"""A 1.6 mm crêpe, resting face at z=0. The mottling stays put through a fold."""

import numpy as np

from core.materials import finish, linear
from core.primitives import mesh

THICKNESS = .16
PLAIN = '#f1d599'
SPINACH = '#81ad51'


def _face(name, colors):
    mat = finish(name, colors[1], .51)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = nodes['Principled BSDF']
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 15
    noise.inputs['Detail'].default_value = 4.3
    noise.inputs['Roughness'].default_value = .64
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Generated'], noise.inputs['Vector'])
    ramp = nodes.new('ShaderNodeValToRGB')
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    stops = ramp.color_ramp.elements
    stops[0].position, stops[1].position = .26, .65
    stops.new(.49)
    stops.new(.57)
    for elem, color in zip(stops, colors):
        elem.color = linear(color)
    links.new(ramp.outputs['Color'], shader.inputs['Base Color'])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .29
    bump.inputs['Distance'].default_value = .043
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    links.new(bump.outputs['Normal'], shader.inputs['Normal'])
    return mat


def crepe_materials(*, spinach=False):
    """The longer-cooked face is uppermost on the plate."""
    if spinach:
        top = ('#b9d765', '#87b944', '#598b28', '#8e5218')
        bottom = ('#b6d975', '#8bc44b', '#77ac35', '#806224')
        rim = '#698121'
    else:
        top = ('#ffe7a4', '#ffd17b', '#de8728', '#99430e')
        bottom = ('#fff1c8', '#ffdd91', '#f3b455', '#c07026')
        rim = '#ce7524'
    return _face('Golden lace', top), _face('Tender side', bottom), finish('Crisp edge', rim, .53)


def crepe(parent=None, *, radius=11.5, spinach=False):
    # Mapping a square to a disc leaves quads along the turner's contact line.
    n = 65
    u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    x, y = u*np.sqrt(1-v*v*.5), v*np.sqrt(1-u*u*.5)
    angle = np.arctan2(y, x)
    edge = .073*np.cos(7*angle)+.059*np.sin(21*angle)+.042*np.cos(37*angle)
    r = radius+edge*(x*x+y*y)**4
    coords = np.stack((r*x, r*y, np.full_like(r, THICKNESS)), axis=-1).reshape(-1, 3)
    faces = [(i, i+1, i+1+n, i+n) for i in range(n*(n-1)) if i%n != n-1]
    top, bottom, rim = crepe_materials(spinach=spinach)
    sheet = mesh('Spinach crêpe' if spinach else 'Crêpe', coords, faces, top,
                 parent=parent, smooth=True)
    sheet.data.materials.append(bottom)
    sheet.data.materials.append(rim)
    shell = sheet.modifiers.new('Thin cooked rim', 'SOLIDIFY')
    shell.thickness = THICKNESS
    shell.offset = -1
    shell.material_offset = 1
    shell.material_offset_rim = 2
    return sheet
