"""Firm mozzarella for coarse grating, with soft-edged curls from the cut face."""

from math import cos, sin, tau

import bpy

from core.materials import finish
from core.primitives import group, link, sections

CURD = '#fff6db'


def block():
    root = group('Grating piece')
    root['role'] = 'soft'
    # Flat contact face, elliptical shoulders. The rear stays rounded right to the heel.
    profile = [(0, 1), (-.27, 1.01), (-5.35, 1), (-5.8, .97), (-6.22, .82), (-6.37, .6)]
    rings = []
    for y, size in profile:
        ring = []
        for k in range(32):
            a = tau*k/32
            radius = size*(1+.044*cos(5*a)-.075*cos(4*a))
            ring.append((2.61*cos(a)*radius, y, 2.08*sin(a)*radius))
        rings.append(ring)
    cheese = sections('Mozzarella curd', rings, finish('Whole milk', CURD, .33), root)
    cheese.data.shade_smooth()
    cheese.data.polygons[0].use_smooth = False
    cheese.shape_key_add(name='Whole')
    cut = cheese.shape_key_add(name='Heel')
    for v in cut.data:
        v.co.y = min(0, v.co.y+6.34)
    return root, cut


def shreds(parent, i):
    pair = group('Grated mozzarella', parent=parent)
    pair['role'] = 'soft'
    for side in (-1, 1):
        variant = (i+side) % 12
        name = f'Milk curl {variant}'
        data = bpy.data.meshes.get(name)
        if data:
            strand = link('Cheese shred', data, (0, 0, 0), pair)
        else:
            rings = []
            for k in range(7):
                t = (k-3)/3
                x = (1+.21*sin(variant))*t
                y = .095*sin(4*t+variant)
                z = (.14+.13*cos(variant))*t*t
                rings.append([(x, y+.165*cos(a), z+.156*(1+sin(a))) for a in
                              (tau*j/8 for j in range(8))])
            strand = sections('Cheese shred', rings, CURD if variant%2 else '#fffef3', pair)
            strand.data.name = name
            strand.data.shade_smooth()
        strand.location.y = side*.18
        strand.rotation_euler.z = .13*sin(variant)
    return pair
