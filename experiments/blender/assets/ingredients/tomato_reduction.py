"""Thick tomato pulp, spoon depressions with raised edges and softened pieces."""

from math import cos, exp, hypot, sin

from assets.cookware.skillet import FLOOR
from assets.ingredients.blanch_tomato import cell
from core.materials import finish, linear
from core.primitives import lathe
from effects.liquids import liquid

WELLS = ((-5.73, 5.18), (5.41, 5.46), (5.59, -5.16), (-5.53, -5.68))
FRESH = '#eb4823'
COOKED = '#c73517'
LEVEL = 1.86
FULL = 2.19


def texture(x, y):
    return .062*sin(3*x+.67*y)+.069*cos(2.4*y-.55*x)+.053*sin(5.2*x+4.3*y)


def hollow(d):
    return .43*exp(-((d-4.1)/.61)**2)-.97*exp(-(d/2.97)**4)


def thick_sauce():
    # The spoon exposes the darker caramelised tomato near the skillet floor.
    sauce = finish('Reduced tomato', COOKED, .31)
    nodes, links = sauce.node_tree.nodes, sauce.node_tree.links
    geometry = nodes.new('ShaderNodeNewGeometry')
    split = nodes.new('ShaderNodeSeparateXYZ')
    links.new(geometry.outputs['Position'], split.inputs[0])
    depth = nodes.new('ShaderNodeMapRange')
    depth.inputs['From Min'].default_value = FLOOR+.38
    depth.inputs['From Max'].default_value = LEVEL+.05
    links.new(split.outputs['Z'], depth.inputs[0])
    mix = nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value = linear('#81230e')
    mix.inputs[2].default_value = linear(COOKED)
    links.new(depth.outputs[0], mix.inputs[0])
    links.new(mix.outputs[0], nodes.get('Principled BSDF').inputs['Base Color'])
    return sauce


def puree(pan, shade):
    profile = [(0, FLOOR), (14.3, FLOOR), (14.87, .61), (15.08, 1.21),
               *((i*.25, LEVEL) for i in range(60, -1, -1))]
    sauce = liquid(lathe('Tomato reduction', profile, shade, parent=pan, n=160))
    for v in sauce.data.vertices:
        x, y, z = v.co
        if z > 1.3:
            v.co.z += texture(x, y)
    sauce.shape_key_add(name='Reduced sauce')
    return sauce


def well(sauce, x, y):
    depression = sauce.shape_key_add(name='Spoon well', from_mix=False)
    for p in depression.data:
        u, v, z = p.co
        if z > 1.3:
            d = hypot(u-x, v-y)
            if d < 5.92:
                p.co.z += hollow(d)-.84*texture(u, v)*exp(-(d/3.5)**4)
    return depression


def pulp(parent, i):
    piece = cell(parent, i//3%3, i%3)
    piece['role'] = 'soft'
    lo = [min(v.co[k] for v in piece.data.vertices) for k in range(3)]
    hi = [max(v.co[k] for v in piece.data.vertices) for k in range(3)]
    for v in piece.data.vertices:
        v.co.x -= (lo[0]+hi[0])/2
        v.co.y -= (lo[1]+hi[1])/2
    piece.shape_key_add(name='Fresh cut')
    soft = piece.shape_key_add(name='Collapsed pulp')
    for v in soft.data:
        x, y, z = v.co
        v.co = x*1.04, y*1.07, z*(.87+.09*sin(i+3*x-y))/hi[2]
    return piece, soft


def shades():
    return [finish('Tomato flesh', color, .29) for color in ('#eb4824', '#d73716', '#f96931', '#ba2e16')]
