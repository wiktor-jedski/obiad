"""Mottled golden browning of wet potato slices as the butter melts."""

from core.materials import finish, linear


def crust(baking):
    material = finish('Golden butter crust', '#ffe8ad', .32)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes['Principled BSDF']
    noise = nodes.new('ShaderNodeTexNoise')
    noise.noise_dimensions = '4D'
    noise.inputs['Scale'].default_value = .86
    noise.inputs['Detail'].default_value = 3.25
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Object'], noise.inputs['Vector'])
    links.new(nodes.new('ShaderNodeObjectInfo').outputs['Random'], noise.inputs['W'])
    ramp = nodes.new('ShaderNodeValToRGB')
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    colors = ramp.color_ramp.elements
    colors.remove(colors[1])
    for i, (stop, shade) in enumerate(((.22, '#ffefae'), (.45, '#ffc553'),
                                       (.55, '#f19829'), (.62, '#b35511'), (.72, '#873309'))):
        entry = colors.new(stop) if i else colors[0]
        entry.position = stop
        if baking:
            entry.color = linear('#ffe8ad')
            entry.keyframe_insert('color', frame=40)
        entry.color = linear(shade)
        if baking:
            entry.keyframe_insert('color', frame=70)
    links.new(ramp.outputs['Color'], shader.inputs['Base Color'])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .38
    bump.inputs['Distance'].default_value = .088
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    links.new(bump.outputs['Normal'], shader.inputs['Normal'])
    return material
