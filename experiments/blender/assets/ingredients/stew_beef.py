"""Marbled chuck, cut into two hand-sized steaks, strips and dice."""

from math import sin

from core.materials import finish, linear
from core.primitives import box, group, sections

PITCH = 3.2
THICKNESS = 2.95


def chuck_finish(sear=None, *, cooked=False, variant=0):
    """Use the same fat seams through the change from raw to seared."""
    m = finish('Chuck', '#ba3631', .4)
    nodes, links = m.node_tree.nodes, m.node_tree.links
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = .51
    noise.inputs['Detail'].default_value = 2.6
    noise.inputs['Distortion'].default_value = .45
    coords = nodes.new('ShaderNodeTexCoord')
    links.new(coords.outputs['Object'], noise.inputs['Vector'])
    ramp = nodes.new('ShaderNodeValToRGB')
    stops = ramp.color_ramp.elements
    stops[0].position = .26
    stops[1].position = .74
    for p in (.46, .5, .517, .54, .62):
        stops.new(p)
    raw = ('#831c24', '#b62d31', '#d6574f', '#f4aea0', '#ce4840', '#ab252c', '#fbd3b3')
    browned = ('#542615', '#843c1d', '#a3542a', '#b76736', '#a55129', '#783619', '#d38750')
    for i, stop in enumerate(stops):
        stop.color = linear(browned[i] if cooked else raw[i])
        if sear:
            stop.keyframe_insert('color', frame=sear[0])
            stop.color = linear(browned[i])
            stop.keyframe_insert('color', frame=sear[1])
    noise.inputs['Scale'].default_value += .064*variant
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    shader = nodes['Principled BSDF']
    links.new(ramp.outputs['Color'], shader.inputs['Base Color'])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .23
    bump.inputs['Distance'].default_value = .11
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    links.new(bump.outputs['Normal'], shader.inputs['Normal'])
    return m


def steak(loc, material, *, rows=4, columns=4):
    return box('Chuck strip' if rows == 1 else 'Beef steak', loc,
               (columns*PITCH, rows*PITCH, THICKNESS), material, .15 if rows == 1 else .51)


def chunk(index, material, parent=None, *, cooked=False):
    root = group('Beef portion', parent=parent)
    root['body'] = root.name
    w = 1.4 if cooked else PITCH/2
    h = 2.64 if cooked else THICKNESS
    rings = []
    for layer, z in enumerate((0, h*.52, h)):
        rings.append([(x*(w-.12+.11*sin(13*index+layer*7+k*3)),
                       y*(w-.09+.08*sin(4*index+layer*5+k)), z)
                      for k, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))])
    sections('Beef cube', rings, material, root, .29)
    return root
