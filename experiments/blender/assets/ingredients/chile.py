"""Wet chile flakes, measured seasonings and vegetable cuts in the dressing."""

from math import atan2, cos, hypot, pi, sin, tau
from random import Random

from assets.ingredients.aromatic_cuts import matchstick, scallion
from core.materials import finish, linear
from core.primitives import arc, cyl, group, lathe, sections, tube
from effects.liquids import liquid

# The spoon works the centre track fastest. The solids move with three separate
# currents, each of which keeps its own packing throughout the sweep.
CURRENTS = ((0, 2.91, 1.29), (3.15, 5.96, 2), (6.12, 9.05, .52))
RAW = {'onion': '#fff7da', 'carrot': '#fa701d', 'radish': '#f6f7d4', 'scallion': '#63a935'}
DRESSED = {'onion': '#ffd18c', 'carrot': '#ff962e', 'radish': '#ffd18c', 'scallion': '#458637'}


def _ground(name, palette, grain, roughness):
    """Coarse dark flakes and brighter broken seeds in object-space centimetres."""
    material = finish(name, palette[0], roughness)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = grain
    noise.inputs['Detail'].default_value = 2
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Object'], noise.inputs['Vector'])
    shades = nodes.new('ShaderNodeValToRGB')
    ramp = shades.color_ramp
    ramp.elements.remove(ramp.elements[1])
    for i, color in enumerate(palette):
        value = .32+.37*i/(len(palette)-1)
        point = ramp.elements.new(value) if i else ramp.elements[0]
        point.position = value
        point.color = linear(color)
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .58
    bump.inputs['Distance'].default_value = .18
    shader = nodes['Principled BSDF']
    links.new(noise.outputs['Fac'], shades.inputs['Fac'])
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    links.new(bump.outputs['Normal'], shader.inputs['Normal'])
    links.new(shades.outputs['Color'], shader.inputs['Base Color'])
    return material


def paste(parent, radius=9, depth=1):
    """A portion with its flat bottom at local z=0. Outer edge rolls down to the bowl."""
    pepper = _ground('Hydrated chile', ('#8f160d', '#a81d0a', '#d32f0d', '#f84a12', '#ffad38'), 1.94, .36)
    rng = Random(606)
    rings = max(10, round(radius*5))
    top = [(.95*radius*i/rings, depth) for i in range(rings, -1, -1)]
    profile = [(0, 0), (.97*radius, 0), (radius, depth*.23), (.99*radius, depth*.77), *top]
    body = lathe('Chile paste', profile, pepper, parent=parent, n=max(32, round(12*radius)))
    body['role'] = 'soft'
    for v in body.data.vertices:
        x, y, z = v.co
        angle = atan2(y, x)
        edge = 1+.023*sin(7*angle)+.019*cos(11*angle)
        v.co.x *= edge
        v.co.y *= edge
        if z > 0:
            ripple = sin(1.7*hypot(x, y)+2*angle)*min(1, hypot(x, y)/2)
            wobble = .058*sin(3*x+y)+.042*cos(x-4*y)+rng.uniform(-.082, .082)
            v.co.z *= 1+wobble+.10*ripple
    return body


def fish_sauce(parent):
    amber = finish('Fermented fish sauce', '#9c4516', .16)
    pool = liquid(cyl('Amber fish sauce', (0, 0, .125), 8.53, .25, amber, .09, parent, n=96))
    for r, a, end in [(8.29, .15, .55), (8.19, 2.4, 3.08), (8.27, 4.01, 4.6), (7.94, 4.16, 4.36)]:
        tube('Brine glint', arc(r, a, end, .126), .057, '#ffb562', pool)
    return pool


def seasonings(parent):
    """Heaps partially wetted by fish sauce; crumble and draw them into the paste."""
    rng = Random(213)
    for name, x, y, radius, depth, grain, colors in (
        ('Gochugaru', -3.32, .06, 4.93, 3.45, 1.72, ('#8f160d', '#c6230b', '#fc4812', '#ffad38')),
        ('Fine salt', 1.74, -4.92, 1.83, 1.65, 6, ('#d6dde4', '#fafcff', '#fffffe')),
        ('Granulated sugar', 5.43, -2.35, 2.32, 1.78, 4.4, ('#da9f55', '#ffe4ad', '#fff4da')),
        ('Crushed garlic', 1.92, 4.47, 2.79, 2.25, 1.55, ('#dca460', '#fff1be', '#fff8d5')),
        ('Crushed ginger', 5.98, 1.82, 1.64, 1.27, 1.77, ('#c26c10', '#ffab2c', '#ffe16e')),
    ):
        shader = _ground(name, colors, grain, .8)
        profile = [(0, 0), (radius, 0)]
        for i in range(20, -1, -1):
            t = i/20
            profile.append((radius*t, depth*(1-.91*t**1.4)))
        mound = lathe(name, profile, shader, (x, y, 0), parent, 64)
        mound['role'] = 'soft'
        for v in mound.data.vertices:
            if v.co.z > 0:
                v.co.z *= rng.uniform(.91, 1.09)
                v.co.x *= rng.uniform(.95, 1.05)
                v.co.y *= rng.uniform(.95, 1.05)
        yield mound


def _petal(parent, shade):
    """A separated curved layer of a thin onion half-moon."""
    rings = []
    for i in range(17):
        a = (i-8)*.075
        rings.append([(r*sin(a), r*cos(a)-2.48, z)
                      for r, z in ((2.54, 0), (2.9, 0), (2.9, .51), (2.54, .51))])
    sections('Onion crescent', rings, shade, parent, .064)


def _places(rng, band, cuts):
    """Pack short capsules in an annulus. Reserve space for the paddle at entry."""
    low, high, _ = CURRENTS[band]
    used = []
    if band == 1:
        used.append((4.55*cos(-.2), 4.55*sin(-.2), 1.54))
    for kind in cuts:
        width = {'scallion': .71, 'onion': .46}.get(kind, .23)
        for attempt in range(500):
            r = rng.uniform(low+width, high-width)
            angle = rng.uniform(0, tau)
            # Loose clusters as the prepared cuts go in, not alternating rings.
            if attempt < 60:
                angle = list(RAW).index(kind)*pi/2+rng.uniform(-1.04, 1.04)
            x, y = r*cos(angle), r*sin(angle)
            yaw = angle+pi/2+rng.uniform(-.94, .94)
            line = [(x+i*.3*cos(yaw), y+i*.3*sin(yaw)) for i in range(-5, 6)]
            if any(not low+width <= hypot(u, v) <= high-width for u, v in line):
                continue
            if any((u-p)**2+(v-q)**2 < (width+w)**2 for p, q, w in used for u, v in line):
                continue
            used.extend((u, v, width) for u, v in line)
            yield kind, x, y, yaw
            break
        else:
            raise ValueError(f'No clear position for {kind} in stirring band {band}')


def vegetables(parent, shades):
    """Build the same arrangement for both dressing and subsequent transfer."""
    rng = Random(115)
    for band, (greens, onions, pairs) in enumerate(((0, 1, 1), (2, 2, 2), (5, 4, 5))):
        cuts = ['scallion']*greens+['onion']*onions+['carrot', 'radish']*pairs
        for kind, x, y, yaw in _places(Random(115+band), band, cuts):
            root = group('Dressed '+kind, (x, y, .82), parent)
            root['body'] = root.name
            shade = shades[kind]
            if kind == 'scallion':
                scallion(root, rng.choice((1, 2, 4)), material=shade)
                yaw -= pi/2
            elif kind == 'onion':
                _petal(root, shade)
            else:
                matchstick(root, 3.12, carrot=kind == 'carrot', material=shade)
            root.rotation_euler.z = yaw
            yield root, kind, band


def dressed_cuts(parent):
    for root, _, band in vegetables(parent, DRESSED):
        angle = tau*CURRENTS[band][2]
        x, y, z = root.location
        root.location = x*cos(angle)-y*sin(angle), x*sin(angle)+y*cos(angle), z
        root.rotation_euler.z += angle
