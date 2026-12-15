"""Oval spoonfuls, rounded mounds and pressed fritters, with two independent crusts."""

from dataclasses import dataclass
from math import tau

import numpy as np

from assets.utensils.tablespoon import ASPECT
from core.materials import finish, linear
from core.primitives import sections


@dataclass(frozen=True)
class Mixture:
    meal: int
    radius: float
    thickness: float
    heap: float
    mound: float
    crumb: tuple[str, ...]
    crust: tuple[str, ...]
    fleck: str


CHEESE = Mixture(38, 3.5, 1.65, 3.06, 3.84,
                 ('#b67934', '#edbf78', '#ffe6ad', '#fff8dc'),
                 ('#59230c', '#ba5d1d', '#edab54', '#ffe5ae'), '#3e8028')
POTATO = Mixture(40, 3.06, .82, 1.08, 2.28,
                 ('#dc6116', '#f4cb69', '#ffe297', '#fff1be'),
                 ('#792806', '#c75c0c', '#ec9c2c', '#ffd77b'), '#38752c')
ZUCCHINI = Mixture(43, 3.36, 1.07, 1.87, 2.91,
                   ('#2e681f', '#a8c654', '#d2e27b', '#f0f3b4'),
                   ('#564118', '#aa6118', '#dda62f', '#f8dc6c'), '#26561d')
GOLDEN = ((1, 1),)


def _surface(mix, sear):
    """Curds or short, crossing grated fibres, with green flecks in the crust."""
    mat = finish('Fritter crumb', mix.crumb[1], .45)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = nodes['Principled BSDF']
    xyz = nodes.new('ShaderNodeTexCoord').outputs['Object']

    def grain(stretch, angle):
        mapping = nodes.new('ShaderNodeMapping')
        mapping.inputs['Rotation'].default_value[2] = angle
        mapping.inputs['Scale'].default_value = stretch
        links.new(xyz, mapping.inputs['Vector'])
        noise = nodes.new('ShaderNodeTexNoise')
        links.new(mapping.outputs[0], noise.inputs['Vector'])
        noise.inputs['Scale'].default_value = 1.
        noise.inputs['Detail'].default_value = 1.7
        noise.inputs['Distortion'].default_value = .38
        return noise.outputs['Fac']

    if mix is CHEESE:
        texture = grain((1.85, 2.1, 2), 0)
    else:
        # Overlay the fine cross-grain on the longer shavings.
        layers = nodes.new('ShaderNodeMixRGB')
        layers.inputs[0].default_value = .34
        links.new(grain((.53, 3.8, 1.6), .8), layers.inputs[1])
        links.new(grain((4.3, .56, 1.6), -.3), layers.inputs[2])
        texture = layers.outputs[0]
    ramp = nodes.new('ShaderNodeValToRGB')
    links.new(texture, ramp.inputs[0])
    stops = ramp.color_ramp.elements
    stops.remove(stops[1])
    for i, pos in enumerate((.375, .485, .525, .65)):
        stop = stops.new(pos) if i else stops[0]
        stop.position = pos
        raw = np.array(linear(mix.crumb[i]))
        cooked = np.array(linear(mix.crust[i]))
        stop.color = raw
        for f, fraction in sear:
            stop.color = raw+(cooked-raw)*fraction
            stop.keyframe_insert('color', frame=f)
    flecks = nodes.new('ShaderNodeValToRGB')
    flecks.color_ramp.elements[0].position = .61 if mix is ZUCCHINI else .65
    flecks.color_ramp.elements[1].position = .665 if mix is ZUCCHINI else .715
    links.new(grain((1.32, 2.91, 2), 1.75), flecks.inputs[0])
    finish_color = nodes.new('ShaderNodeMixRGB')
    links.new(flecks.outputs[0], finish_color.inputs[0])
    links.new(ramp.outputs[0], finish_color.inputs[1])
    finish_color.inputs[2].default_value = linear(mix.fleck)
    links.new(finish_color.outputs[0], shader.inputs['Base Color'])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .59
    bump.inputs['Distance'].default_value = .14
    links.new(texture, bump.inputs['Height'])
    links.new(bump.outputs[0], shader.inputs['Normal'])
    return mat


def _rings(mix, seed, shape):
    angle = np.arange(56)*tau/56
    wobble = (.042*np.sin(5*angle+seed)+.024*np.cos(13*angle+seed*3)
              +.023*np.cos(23*angle+.7*seed))
    if mix is CHEESE:
        wobble *= .56
    # The bowl of the spoon is upside down at release. Its concave side
    # matches the last rings; the free dome is the first part to touch down.
    if shape == 'spoon':
        profile = ((.24, -1), (.59, -.95), (1.04, -.8), (1.38, -.56), (1.6, -.33),
                   (1.68, -.17), (1.72, 0), (1.66, .22), (1.35, .73), (.79, 1.11),
                   (.48, 1.17), (.24, 1.21))
    elif shape == 'mound':
        profile = ((.15, 0), (.44, 0), (.69, 0), (.85, .03), (.96, .13), (1, .32),
                   (.97, .5), (.89, .68), (.72, .81), (.51, .93), (.31, .985), (.12, 1))
    else:
        profile = ((.15, 0), (.44, 0), (.69, .006), (.87, .04), (.96, .17), (.997, .38),
                   (1, .57), (.965, .79), (.86, .95), (.68, .99), (.38, 1), (.15, 1))
    for j, (r, z) in enumerate(profile):
        ripple = np.sin(angle*17+2.4*j+seed)
        if shape == 'spoon':
            width = r*(1+.35*wobble) if z < 0 else r
            x, y = width*ASPECT, width
            height = min(0, z)*mix.heap+max(0, z)
        else:
            mound = shape == 'mound'
            radius = mix.radius*(.75 if mound else 1.)
            x = y = r*radius*(1+wobble+.014*ripple)
            if mound:
                x, y = x*1.1, y*.91
            height = z*(mix.mound if mound else mix.thickness)-mix.thickness/2
            if 2 <= j <= 9:
                height += ripple*min(.053, z*.56, (1-z)*.56)
        yield np.stack((x*np.cos(angle), y*np.sin(angle), np.broadcast_to(height, angle.shape)), axis=1)


def fritter(mix, index, *, initial='cake', lower=(), upper=(), wall=None):
    """Pivot midway through the pressed cake. Keep the same mesh through release and pressing."""
    cake = sections('Fritter', list(_rings(mix, index, initial)), _surface(mix, lower), None)
    cake.data.shade_smooth()
    if wall:
        cake['inside'] = wall
    if upper != lower:
        cake.data.materials.append(_surface(mix, upper))
        for face in cake.data.polygons:
            face.material_index = int(face.center.z > 0)
    return cake


def reshape(cake, mix, index, shape, start, end):
    """Each stage is relative to the preceding shape, not an object scale."""
    if not cake.data.shape_keys:
        cake.shape_key_add(name='Portion')
    previous = cake.data.shape_keys.key_blocks[-1]
    target = cake.shape_key_add(name=shape.title())
    target.relative_key = previous
    points = np.array(list(_rings(mix, index, shape)), dtype='f')
    target.data.foreach_set('co', points.ravel())
    for frame, amount in ((start, 0), (end, 1)):
        target.value = amount
        target.keyframe_insert(data_path='value', frame=frame)
    return target
