"""One 125 g portion: a rough square of mince pressed into a 10 cm round."""

from math import cos, sin, sqrt
from random import Random

import numpy as np

from core.materials import finish, linear
from core.primitives import ball, group, sections

HALF = .835
RADIUS = 5.04
BLOCK = 2.98
GRID = 5.63
CENTRES = ((GRID, GRID), (GRID, -GRID), (-GRID, GRID), (-GRID, -GRID))
SEARED = ((1, 1),)


def minced_meat(shades, *, cooked=()):
    """Colour fat and lean fibres separately; the same grain survives browning."""
    material = finish('Mince', shades[0], .51)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes['Principled BSDF']
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 1.86
    noise.inputs['Detail'].default_value = 2.6
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Object'], noise.inputs[0])
    ramp = nodes.new('ShaderNodeValToRGB')
    colors = ramp.color_ramp.elements
    colors.remove(colors[1])
    brown = ('#471d13', '#844025', '#a56038', '#c4824b')
    for i, stop in enumerate((.27, .49, .6, .69)):
        entry = colors.new(stop) if i else colors[0]
        entry.position = stop
        raw = np.array(linear(shades[i]))
        entry.color = raw
        for f, fraction in cooked:
            entry.color = raw+(np.array(linear(brown[i]))-raw)*fraction
            entry.keyframe_insert('color', frame=f)
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    links.new(ramp.outputs['Color'], shader.inputs['Base Color'])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .46
    bump.inputs['Distance'].default_value = .19
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    links.new(bump.outputs[0], shader.inputs['Normal'])
    return material


def mince_profile(seed, press=1.):
    a = np.arange(72)*np.pi/36
    x, y = np.cos(a), np.sin(a)
    shape = (x**12+y**12)**(-1/12)
    wobble = .049*np.sin(7*a+seed)+.057*np.cos(23*a+3*seed)+.028*np.sin(29*a+seed)
    # Keep the cut faces straight until the portions have been separated.
    r = (BLOCK-.073)*shape*(1-press)+(RADIUS+wobble)*press
    rings = []
    half = HALF*press+1.91*(1-press)
    for inset, lift in ((.38, 0), (.14, .04), (.04, .18), (0, .39),
                        (.025, .61), (.045, .84), (.16, .95), (.38, 1)):
        reach = r-inset+.043*np.sin(a*19+lift*9+seed)*press
        rings.append(np.stack((reach*x, reach*y, np.full_like(x, 2*half*lift-HALF)), axis=1))
    return np.array(rings)


def patty(i, *, lower=(), upper=(), block=False, inside=None):
    root = group(f'Patty {i+1}')
    if inside:
        root['inside'] = inside
    shades = ('#962831', '#d5524b', '#e87c6a', '#ffcf9f')
    body = sections('Ground beef', mince_profile(i, 0 if block else 1),
                    minced_meat(shades, cooked=lower), root)
    body.data.shade_smooth()
    if upper != lower:
        body.data.materials.append(minced_meat(shades, cooked=upper))
        for face in body.data.polygons:
            if face.center.z > .05:
                face.material_index = 1
    return root, body


def pepper(root, seed, side):
    rng = Random(541+seed+8*side)
    for j in range(16):
        angle = j*2.4+rng.uniform(-.22, .22)
        r = 4.12*sqrt((j+.5)/16)
        point = (r*cos(angle), r*sin(angle), side*(HALF+.005))
        grain = ball('Ground pepper', point, (.175, .136, .031), '#2d211b', root, (0, 0, angle))
        grain['role'] = 'particle'
        yield grain
