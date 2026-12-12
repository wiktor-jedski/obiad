"""A kitchen counter below a casement with a view over the neighbouring roofs."""

from core.materials import mat
from core.primitives import box, group, mesh


def kitchen():
    root = group('Kitchen')
    box('Oak counter', (0, -2, -1.42), (76, 43, 2.84), '#c89871', .37, root)
    box('Rear wall', (0, 20, 16), (74, 1, 32), '#bed4d3', .1, root)
    for i in range(-2, 3):
        box('Tile joint', (0, 19.47, 13+5*i), (72, .075, .093), '#e3ece4', .023, root)
    for i in range(-3, 4):
        box('Tile joint', (i*9, 19.47, 15), (.093, .075, 30), '#e3ece4', .023, root)
    for x in (-19, 19):
        box('Casement', (x, 18.33, 14), (1.34, 1.93, 23), '#f3e7d4', .14, root)
    box('Window sill', (0, 17.76, 3.13), (40.6, 3.7, 1.24), '#e6d4ba', .18, root)
    box('Mullion', (0, 18.14, 14), (.89, 1.76, 22), '#f3e7d4', .11, root)
    sky = mat('#fac589').copy()
    nodes, links = sky.node_tree.nodes, sky.node_tree.links
    axis = nodes.new('ShaderNodeSeparateXYZ')
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Generated'], axis.inputs[0])
    mix = nodes.new('ShaderNodeMixRGB')
    links.new(axis.outputs['Z'], mix.inputs[0])
    emit = nodes.new('ShaderNodeEmission')
    links.new(mix.outputs[0], emit.inputs[0])
    links.new(emit.outputs[0], nodes['Material Output'].inputs[0])
    box('Sky', (0, 19.15, 14.5), (37, .1, 22), sky, parent=root)
    windows = mat('#ffbf63').copy()
    shader = windows.node_tree.nodes['Principled BSDF']
    shader.inputs['Emission Color'].default_value = (.86, .51, .12, 1)
    for x, w, h in ((-15, 3.6, 6), (-9.8, 2.1, 7.31), (-4, 4.12, 5.88),
                    (5.16, 5.27, 7.1), (12, 2.3, 6.3), (16, 2.46, 7.38)):
        mesh('Gable', [(x-w, 18.94, 3.5), (x+w, 18.94, 3.5), (x+w, 18.94, h),
                       (x, 18.94, h+1.68), (x-w, 18.94, h)], [(0, 1, 2, 3, 4)], '#405974', parent=root)
        for side in (-1, 1):
            box('Window light', (x+side*w*.42, 18.88, h-.92), (.69, .075, 1.02), windows, .04, root)
    return mix.inputs[1], mix.inputs[2], shader.inputs['Emission Strength']
