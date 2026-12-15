"""A fine edible sheet with independently cooked faces and a gently scalloped rim."""

import numpy as np

from assets.cookware.skillet import FLOOR
from core.materials import finish, linear
from core.primitives import mesh

RADIUS = 14.2
THICKNESS = .2
CENTRE = FLOOR+.07+THICKNESS/2


def _surface(name, shades, *, cooking=None):
    """The noise is attached to the original sheet, not its deformed bounding box."""
    mat = finish(name, shades[1], .45)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 11
    noise.inputs['Detail'].default_value = 4
    noise.inputs['Roughness'].default_value = .66
    coords = nodes.new('ShaderNodeTexCoord')
    links.new(coords.outputs['Generated'], noise.inputs['Vector'])
    ramp = nodes.new('ShaderNodeValToRGB')
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    stops = ramp.color_ramp.elements
    stops[0].position, stops[1].position = .32, .64
    stops.new(.52)
    for elem, shade in zip(stops, shades):
        elem.color = linear(shade)
    mix = nodes.new('ShaderNodeMixRGB')
    links.new(ramp.outputs['Color'], mix.inputs[2])
    links.new(mix.outputs[0], nodes.get('Principled BSDF').inputs['Base Color'])
    if cooking:
        start, end, raw = cooking
        mix.inputs[1].default_value = linear(raw)
        for f, amount in ((start, 0), (end, 1)):
            mix.inputs[0].default_value = amount
            mix.inputs[0].keyframe_insert('default_value', frame=f)
    else:
        mix.inputs[0].default_value = 1
    return mat


def omelette(parent=None, *, stage='cooked'):
    # A square grid mapped to a disc gives continuous transverse creases without
    # a polar singularity where the four edges meet.
    n = 97
    u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    x, y = u*np.sqrt(1-v*v*.5), v*np.sqrt(1-u*u*.5)
    a = np.arctan2(y, x)
    dist = x*x+y*y
    rim = RADIUS+dist**4*(.088*np.sin(17*a)+.069*np.cos(23*a)+.052*np.sin(39*a))
    z = (.024+.018*np.sin(26*a))*dist**8
    coords = np.stack((x*rim, y*rim, z), axis=-1).reshape(-1, 3)
    faces = [(i, i+1, i+1+n, i+n) for i in range(n*(n-1)) if i%n != n-1]
    raw, pale = '#ffbd27', '#ffdc5a'
    top = _surface('Second side', (pale,)*3 if stage == 'pour' else ('#c26d1b', '#ffcd42', '#ffeb76'),
                   cooking={'pour': (51, 96, raw), 'flip': (61, 99, pale)}.get(stage))
    bottom = _surface('First side', ('#b75616', '#f9b72a', '#ffe567'),
                      cooking=(54, 95, raw) if stage == 'pour' else None)
    egg = mesh('Omelette', coords, faces, top, parent=parent, smooth=True)
    egg.data.materials.append(bottom)
    shell = egg.modifiers.new('Set edge', 'SOLIDIFY')
    shell.thickness = THICKNESS
    shell.offset = 0
    shell.material_offset = 1
    shell.material_offset_rim = 1
    return egg, coords
