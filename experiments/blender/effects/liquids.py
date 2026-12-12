"""Liquid geometry: displace a volume or cut it at a horizontal free surface."""

from core.motion import key
from core.primitives import box, lathe

CUTTER_HALF_HEIGHT = 20


def liquid(obj):
    obj['role'] = 'liquid'
    return obj


def cut_liquid(fluid, cutter, operation):
    liquid(cutter)
    cutter.display_type = 'WIRE'
    cutter.hide_render = True
    mod = fluid.modifiers.new(cutter.name, 'BOOLEAN')
    mod.operation = operation
    mod.solver = 'MANIFOLD'
    mod.object = cutter


def horizontal_cut(name, profile, color, parent):
    """The solid follows its container; the cutting plane stays level in world space."""
    fluid = liquid(lathe(name, profile, color, parent=parent, n=64))
    cutter = box(name+' free surface', (0, 0, 0), (72, 42, 2*CUTTER_HALF_HEIGHT), color)
    cut_liquid(fluid, cutter, 'INTERSECT')
    return cutter


def set_level(plane, frame, height):
    """Keep the top of a horizontal cutter at a world-space height."""
    key(plane, frame, (0, 0, height-CUTTER_HALF_HEIGHT))
