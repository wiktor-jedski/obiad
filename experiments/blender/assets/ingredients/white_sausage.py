"""Fresh pork links. Local Y along the casing, a flattened contact patch at Z=0."""

from math import cos, sin, tau

from core.materials import finish, linear, tint
from core.primitives import group, sections

HEIGHT = 4.34
SCORES = (-3.72, -1.24, 1.24, 3.72)
SLOPE = .24
GLAZE = '#cc691d'


def _skin(glaze, bake):
    m = finish('White sausage', '#f3cdb3', .26)
    nodes, links = m.node_tree.nodes, m.node_tree.links
    shader = nodes['Principled BSDF']
    pos = nodes.new('ShaderNodeTexCoord').outputs['Object']
    grain = nodes.new('ShaderNodeTexNoise')
    grain.inputs['Scale'].default_value = 2.7
    grain.inputs['Detail'].default_value = 1.8
    links.new(pos, grain.inputs['Vector'])
    ramp = nodes.new('ShaderNodeValToRGB')
    colors = ramp.color_ramp.elements
    colors[0].position, colors[0].color = .2, linear('#743e32')
    colors[1].position, colors[1].color = .7, linear('#fff2d6')
    colors.new(.31).color = linear('#d99e85')
    colors.new(.49).color = linear('#f6d5bd')
    links.new(grain.outputs['Fac'], ramp.inputs['Fac'])
    base = ramp.outputs['Color']
    if glaze is not None or bake:
        coords = nodes.new('ShaderNodeSeparateXYZ')
        links.new(pos, coords.inputs[0])
        coating = nodes.new('ShaderNodeValToRGB')
        stops = coating.color_ramp.elements
        stops[0].position, stops[0].color = .25, linear('#594217')
        stops[1].position, stops[1].color = .68, linear('#ffbc4c')
        stops.new(.36).color = linear(GLAZE)
        links.new(grain.outputs['Fac'], coating.inputs['Fac'])
        mix = nodes.new('ShaderNodeMixRGB')
        links.new(base, mix.inputs[1])
        links.new(coating.outputs['Color'], mix.inputs[2])
        height = nodes.new('ShaderNodeMapRange')
        height.inputs[1].default_value = 2.81
        height.inputs[2].default_value = 4.36
        links.new(coords.outputs['Z'], height.inputs[0])
        mask = height.outputs[0]
        if glaze is not None:
            edge = nodes.new('ShaderNodeMath')
            edge.operation = 'GREATER_THAN'
            links.new(coords.outputs['Y'], edge.inputs[0])
            for f, y in glaze:
                edge.inputs[1].default_value = y
                edge.inputs[1].keyframe_insert('default_value', frame=f)
            both = nodes.new('ShaderNodeMath')
            both.operation = 'MULTIPLY'
            links.new(mask, both.inputs[0])
            links.new(edge.outputs[0], both.inputs[1])
            mask = both.outputs[0]
        links.new(mask, mix.inputs[0])
        base = mix.outputs[0]
    if bake:
        noise = nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value = .59
        links.new(pos, noise.inputs['Vector'])
        crust = nodes.new('ShaderNodeValToRGB')
        shade = crust.color_ramp.elements
        shade[0].position, shade[0].color = .3, linear('#662213')
        shade[1].position, shade[1].color = .72, linear('#f99b3e')
        shade.new(.49).color = linear('#ad4019')
        links.new(noise.outputs['Fac'], crust.inputs['Fac'])
        roast = nodes.new('ShaderNodeMixRGB')
        links.new(base, roast.inputs[1])
        links.new(crust.outputs[0], roast.inputs[2])
        for f, v in ((40, 0), (70, 1)):
            roast.inputs[0].default_value = v
            roast.inputs[0].keyframe_insert('default_value', frame=f)
        base = roast.outputs[0]
    links.new(base, shader.inputs['Base Color'])
    return m


def bow(y):
    return -.53*(y/7)**2


def white_sausage(parent=None, *, strikes=None, glaze=None, bake=False):
    """An open score is a shallow V in the skin, never a through cut."""
    link = group('White sausage', parent=parent)
    link['body'] = link.name
    ends = ((7.18, .088), (7.07, .113), (6.94, .071), (6.82, .155), (6.67, .44),
            (6.29, .73), (5.88, .9), (5.42, .97), (4.72, 1))
    rings, grooves = [], []
    for side in (-1, 1):
        if side > 0:
            for score in SCORES:
                grooves.append(len(rings)+2)
                rings.extend((score+d, 1) for d in (-.88, -.34, -.21, 0, .21, .34, .88))
        rings.extend((side*y, radius) for y, radius in (ends if side < 0 else reversed(ends)))
    mesh, depths = [], []
    for row, (s, r) in enumerate(rings):
        ring = []
        for j in range(40):
            u = tau*j/40
            x = 1.89*r*cos(u)+bow(s)
            y = s+SLOPE*x*max(0, min(1, (5.4-abs(s))/.8))
            z = max(0, 2.14+2.2*r*sin(u))
            depth = max(0, .44-1.11*(HEIGHT-z))
            if row-1 in grooves:
                depths.append((grooves.index(row-1), row*40+j, depth))
                if strikes is None:
                    z -= depth
            ring.append((x, y, z))
        mesh.append(ring)
    skin = sections('Natural casing', mesh, _skin(glaze, bake), link)
    skin.data.shade_smooth()
    for i, index in enumerate(grooves):
        raw = '#bd5d48'
        states = [(40, raw), (70, '#ffb552')] if bake else [(1, raw)]
        if strikes:
            frame = strikes[i]
            states = [(frame-1, '#f7d5b9'), (frame+1, raw)]
            if i == 0:
                skin.shape_key_add(name='Intact')
            cut = skin.shape_key_add(name='Slash')
            for number, vert, depth in depths:
                if number == i:
                    cut.data[vert].co.z -= depth
            cut.keyframe_insert('value', frame=frame-1)
            cut.value = 1
            cut.keyframe_insert('value', frame=frame+1)
        skin.data.materials.append(tint(raw, states))
        for row in (index, index+1):
            for k in range(6, 14):
                skin.data.polygons[2+40*row+k].material_index = i+1
    return link
