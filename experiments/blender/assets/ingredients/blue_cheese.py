"""Firm cream-coloured blue with fractured blue-green veins throughout each cube."""

from core.materials import linear, mat
from core.primitives import box

PITCH = 1.83


def blue_cheese_material(*, vein_attribute=None):
    paste = mat('#fff4cf').copy()
    nodes, links = paste.node_tree.nodes, paste.node_tree.links
    coords = nodes.new('ShaderNodeTexCoord')
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 1.21
    noise.inputs['Detail'].default_value = 2.4
    noise.inputs['Distortion'].default_value = .42
    offset = nodes.new('ShaderNodeVectorMath')
    offset.operation = 'ADD'
    links.new(coords.outputs['Object'], offset.inputs[0])
    if vein_attribute:
        seed = nodes.new('ShaderNodeAttribute')
        seed.attribute_type = 'OBJECT'
        seed.attribute_name = vein_attribute
        links.new(seed.outputs['Fac'], offset.inputs[1])
    else:
        links.new(nodes.new('ShaderNodeObjectInfo').outputs['Random'], offset.inputs[1])
    links.new(offset.outputs[0], noise.inputs['Vector'])
    color = nodes.new('ShaderNodeValToRGB')
    ramp = color.color_ramp
    ramp.elements[0].position, ramp.elements[0].color = .31, linear('#245352')
    ramp.elements[1].position, ramp.elements[1].color = .46, linear('#fff4cf')
    ramp.elements.new(.396).color = linear('#5f938a')
    links.new(noise.outputs['Fac'], color.inputs[0])
    links.new(color.outputs[0], nodes['Principled BSDF'].inputs['Base Color'])
    return paste


def cheese_cube(material):
    return box('Blue cheese', (0, 0, 0), (PITCH-.014,)*3, material, .071)
