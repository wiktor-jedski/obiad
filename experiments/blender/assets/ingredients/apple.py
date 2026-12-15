"""A red dessert apple, its stem axis parallel to X. Eighths rest on a cut face."""

from math import acos, cos, pi, sin, sqrt

from core.materials import finish, linear, mat
from core.primitives import ball, group, sections, tube

RADIUS = 3.48
CORE = 1.02
CUT = '#fff2be'
RED = '#c72b21'
# The shoulder turns back towards the dimple instead of ending in a sphere.
PROFILE = ((2.78, .01), (3.03, .47), (3.18, 1.25), (3.13, 1.88), (2.91, 2.46),
           (2.46, 2.96), (1.81, 3.28), (.97, 3.44), (0, RADIUS))


def blush():
    skin = finish('Orchard red', RED, .27)
    nodes, links = skin.node_tree.nodes, skin.node_tree.links
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 3.8
    noise.inputs['Detail'].default_value = 3.7
    ramp = nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = linear('#980e21')
    ramp.color_ramp.elements[1].color = linear('#ffac33')
    ramp.color_ramp.elements.new(.55).color = linear(RED)
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    links.new(ramp.outputs['Color'], nodes['Principled BSDF'].inputs['Base Color'])
    return skin


def whole(parent=None):
    root = group('Red apple', parent=parent)
    outline = [(-x, r) for x, r in PROFILE[:-1]]+list(reversed(PROFILE))
    rings = [[(x, r*cos(i*pi/32), r*sin(i*pi/32)) for i in range(64)] for x, r in outline]
    sections('Apple skin', rings, blush(), root).data.shade_smooth()
    tube('Stalk', [(2.71, 0, 0), (3.41, -.08, .08), (4.11, -.23, .36)], .119, '#68422b', root)
    ball('Calyx', (-2.83, 0, 0), (.19, .29, .29), '#672f18', root)
    return root


def apple_wedge(parent=None, *, flesh=CUT, skin=RED):
    """The flat trimmed heel is at Y = CORE, and the rind reaches Y = RADIUS."""
    piece = group('Apple eighth', parent=parent)
    piece['body'] = piece.name
    rims = []
    for x, r in [(-x, r) for x, r in PROFILE[2:-1]]+list(reversed(PROFILE[2:])):
        h = min(CORE, sqrt(r*r-CORE*CORE)-.01)
        arc = min(pi/4, acos(CORE/r)-.01)
        rims.append([(x, CORE, 0), *((x, r*cos(j*arc/10), r*sin(j*arc/10)) for j in range(11)),
                     (x, CORE, h)])
    wedge = sections('Apple flesh', rims, flesh, piece, .032)
    wedge.data.materials.append(mat(skin))
    for face in wedge.data.polygons:
        if face.index >= 2 and 1 <= (face.index-2)%13 <= 10:
            face.material_index = 1
    return piece


def seed_case(parent):
    core = group('Trimmed core', parent=parent)
    core['body'] = core.name
    rings = [[(x, .006, 0), (x, CORE-.005, 0), (x, CORE-.005, h)]
             for x, h in ((-3.17, .7), (-2.9, 1.01), (2.9, 1.01), (3.17, .7))]
    sections('Apple core', rings, '#e1c48b', core, .028)
    for x in (-.43, .48):
        # A bisected pip sits flush with the 45-degree plane between sectors.
        seed = []
        for i in range(13):
            u = (i-6)/6.1
            r = .13*sqrt(1-u*u)
            seed.append([(x+.36*u, .63+r*(cos(a)+sin(a)), .63+r*(cos(a)-sin(a)))
                         for a in (pi*j/8 for j in range(9))])
        sections('Apple pip', seed, '#582d18', core)
    return core
