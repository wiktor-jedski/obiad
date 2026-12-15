"""Closed crêpe ends, overlap ridge and contact-driven egg, crumb and crust finishes."""

from math import cos, exp, sin, tau

from assets.cookware.dipping_dish import FLOOR
from assets.ingredients.crepe import crepe_materials
from core.materials import finish, linear
from core.primitives import lathe, mesh

RADIUS = 1.94
HALF = 5.57
BED_DEPTH = .79
CRUMBS = ('#a36935', '#fce5a4', '#e3b260')


def _grain(material, toasted=False):
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes['Principled BSDF']
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 5.04
    noise.inputs['Detail'].default_value = 2.45
    noise.inputs['Roughness'].default_value = .7
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Object'], noise.inputs['Vector'])
    ramp = nodes.new('ShaderNodeValToRGB')
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    shades = ('#773305', '#ffb933', '#dc700d') if toasted else CRUMBS
    for stop, position, color in zip(ramp.color_ramp.elements, (.35, .63), shades):
        stop.position, stop.color = position, linear(color)
    ramp.color_ramp.elements.new(.495).color = linear(shades[2])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .78
    bump.inputs['Distance'].default_value = .09
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    links.new(bump.outputs['Normal'], shader.inputs['Normal'])
    return ramp.outputs['Color']


def breadcrumbs():
    material = finish('Fine breadcrumbs', CRUMBS[2], .84)
    shader = material.node_tree.nodes['Principled BSDF']
    material.node_tree.links.new(_grain(material), shader.inputs['Base Color'])
    return material


def crumb_bed(dish):
    profile = [(0, 0), (6.98, 0), (7.18, .27), (7.24, .58), (7.15, .65), (6.81, .7)]
    profile += [(i/3, BED_DEPTH-.005*i+.026*sin(2*i)) for i in reversed(range(21))]
    bed = lathe('Breadcrumbs', profile, breadcrumbs(), (0, 0, FLOOR), dish)
    bed['role'] = 'soft'
    return bed


def _coat(stage, start, stop):
    # The upper and lower halves of the crust must not change in unison. The
    # vertex attribute holds the order in which the turn brings them down.
    if stage == 'golden':
        material = finish('Golden crust', '#da720e', .48)
    elif stage == 'fry':
        material = breadcrumbs()
    else:
        _, material, _ = crepe_materials()
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes['Principled BSDF']
    color = shader.inputs['Base Color']
    if stage == 'golden':
        links.new(_grain(material, True), color)
        return material
    progress = nodes.new('ShaderNodeValue').outputs[0]
    for frame, amount in ((start, -.12), (stop, 1.12)):
        progress.default_value = amount
        progress.keyframe_insert('default_value', frame=frame)
    contact = nodes.new('ShaderNodeAttribute')
    contact.attribute_name = 'Contact order'
    delta = nodes.new('ShaderNodeMath')
    delta.operation = 'SUBTRACT'
    links.new(progress, delta.inputs[0])
    links.new(contact.outputs['Fac'], delta.inputs[1])
    weight = nodes.new('ShaderNodeMapRange')
    weight.inputs['From Max'].default_value = .12
    links.new(delta.outputs[0], weight.inputs[0])
    mix = nodes.new('ShaderNodeMixRGB')
    links.new(weight.outputs[0], mix.inputs[0])
    source = color.links[0].from_socket
    if stage != 'fry':
        wet = nodes.new('ShaderNodeMixRGB')
        wet.inputs[0].default_value = .57
        links.new(source, wet.inputs[1])
        wet.inputs[2].default_value = linear('#ffaf0c')
    if stage == 'egg':
        links.new(source, mix.inputs[1])
        links.new(wet.outputs[0], mix.inputs[2])
        rough = (.51, .16)
    elif stage == 'crumb':
        links.new(wet.outputs[0], mix.inputs[1])
        links.new(_grain(material), mix.inputs[2])
        rough = (.16, .84)
    else:
        links.new(source, mix.inputs[1])
        links.new(_grain(material, True), mix.inputs[2])
        rough = (.84, .48)
    links.new(mix.outputs[0], color)
    sheen = nodes.new('ShaderNodeMapRange')
    sheen.inputs['To Min'].default_value, sheen.inputs['To Max'].default_value = rough
    links.new(weight.outputs[0], sheen.inputs[0])
    links.new(sheen.outputs[0], shader.inputs['Roughness'])
    return material


def croquette(stage, start=1, stop=105, *, seed=0):
    """Origin on long axis X. The folded sides pinch down at each end."""
    rings = [(HALF, .12), (HALF-.07, .56), (HALF-.15, 1.1), (HALF-.25, 1.53),
             (HALF-.41, 1.78), (HALF-.69, 1.89)]
    profile = [(-x, r) for x, r in rings]+[(i*.23, RADIUS) for i in range(-20, 21)]+rings[::-1]
    vertices, faces, order = [], [], []
    n = 64
    for i, (x, r) in enumerate(profile):
        for j in range(n):
            a = tau*j/n
            end = max(0, (abs(x)-4.5)/1.07)
            delta = (a-.79+.042*x*x+.06*sin(3*x+seed)) % tau
            radius = r*(1-.016*(1+sin(2.45*x+3*a+seed))*.5-.022*exp(-delta*6))
            radius -= end*min(.12, r*.31)*(1+cos(3*a+.16*x))
            lip = end*.11*sin(4*a+.34*x)*r
            vertices.append((x+lip, -radius*sin(a), -radius*cos(a)))
            order.append(0 if a > tau-.58 else max(0, (a-.58)/(tau-1.16)))
            if i:
                k = i*n+j
                m = i*n+(j+1)%n
                faces.append((k-n, m-n, m, k))
    faces.extend((tuple(range(n)), tuple(range(len(vertices)-n, len(vertices)))))
    material = crepe_materials()[1] if stage == 'plain' else _coat(stage, start, stop)
    food = mesh('Rolled crêpe', vertices, faces, material, smooth=True)
    if stage not in ('golden', 'plain'):
        attr = food.data.attributes.new('Contact order', 'FLOAT', 'POINT')
        attr.data.foreach_set('value', order)
    return food
