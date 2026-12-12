"""Maple cutting board with its work surface at Z = 0."""

from math import cos, pi, sin

from core.materials import linear, mat
from core.primitives import box, cyl, group, tube

HALF_WIDTH = 19
HALF_DEPTH = 13


def board():
    wood = mat('#d5a171').copy()
    nodes, links = wood.node_tree.nodes, wood.node_tree.links
    coords = nodes.new('ShaderNodeTexCoord')
    scale = nodes.new('ShaderNodeVectorMath')
    scale.operation = 'MULTIPLY'
    scale.inputs[1].default_value = (.085, 1.65, 1.5)
    links.new(coords.outputs['Object'], scale.inputs[0])
    grain = nodes.new('ShaderNodeTexNoise')
    grain.inputs['Scale'].default_value = 1.1
    grain.inputs['Detail'].default_value = 2.5
    links.new(scale.outputs[0], grain.inputs['Vector'])
    mix = nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value = linear('#b97c51')
    mix.inputs[2].default_value = linear('#ecbd87')
    links.new(grain.outputs['Fac'], mix.inputs[0])
    links.new(mix.outputs[0], nodes.get('Principled BSDF').inputs['Base Color'])
    base = group('Board')
    box('Maple', (0, 0, -.94), (2*HALF_WIDTH, 2*HALF_DEPTH, 1.88), wood, .81, base)
    box('End grain', (0, 0, -1.78), (2*HALF_WIDTH-.5, 2*HALF_DEPTH-.5, .76), '#965b3c', .36, base)
    groove = []
    for i, (x, y) in enumerate(((15.9, 9.9), (-15.9, 9.9), (-15.9, -9.9), (15.9, -9.9))):
        for j in range(13):
            a = (i+j/12)*pi/2
            groove.append((x+1.6*cos(a), y+1.6*sin(a), -.065))
    tube('Juice groove', groove + groove[:1], .112, '#ab6d44', base)
    cyl('Hanging eye', (15.25, -9.3, -.047), .82, .1, '#835032', .04, base)
    cyl('Bore', (15.25, -9.3, -.02), .64, .07, '#543829', .03, base)
    return base
