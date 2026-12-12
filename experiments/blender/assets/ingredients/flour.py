"""Powdery flour mound and loose clumps."""

from math import atan2, cos, sin, tau

from core.materials import finish
from core.primitives import ball, lathe


def flour_mound(bowl, rng):
    powder = finish('Wheat flour', '#eed9b0', .89)
    nodes, links = powder.node_tree.nodes, powder.node_tree.links
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 31
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .61
    bump.inputs['Distance'].default_value = .14
    links.new(noise.outputs['Fac'], bump.inputs['Height'])
    links.new(bump.outputs['Normal'], nodes.get('Principled BSDF').inputs['Normal'])
    mound = lathe('Flour mound', [(0, -.62), (2.17, -.44), (2.21, -.08), (2.02, .18),
                                  (1.56, .55), (1.13, .92), (.84, 1.13), (.42, 1.21),
                                  (0, 1.22)], powder, parent=bowl, n=48)
    mound['role'] = 'soft'
    for v in mound.data.vertices:
        x, y, z = v.co
        a = atan2(y, x)
        k = 1+.056*sin(5*a)+.049*cos(3*a)+rng.uniform(-.041, .041)
        v.co = x*k+.25*z, .89*y*k, z+.076*sin(3*a)+rng.uniform(-.068, .068)
    return mound


def flour_clumps(bowl, powder, rng):
    for j in range(64):
        a = rng.uniform(0, tau)
        r = rng.uniform(1.45, 2.8)
        size = rng.uniform(.045, .12 if j > 20 else .33)
        x, y = 1.76+r*cos(a), -.43+.84*r*sin(a)
        crumb = ball('Flour clump', (0, 0, 0), (size*1.22, size*.89, size), powder, bowl)
        crumb['role'] = 'soft'
        yield crumb, x, y, size
