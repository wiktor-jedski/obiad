"""Coriander: scalloped fan leaves on branching stalks and their cut sections."""

from core.primitives import cutout, group, tube

PITCH = 1.75
STEM = '#89bd42'
LEAVES = ('#388c2c', '#56a42f', '#277934')


def _leaf(parent, side, index):
    # The outer lobes spread from a narrow point at the petiole.
    outline = [(.02, -.55), (.45, -.63), (.71, -.78), (.98, -.74), (1.1, -.62), (.99, -.4),
               (1.34, -.52), (1.5, -.43), (1.59, -.22), (1.48, -.06), (1.77, .05),
               (1.87, .28), (1.68, .47), (1.39, .46), (1.25, .36), (1.23, .62),
               (1.05, .76), (.81, .71), (.69, .49), (.73, .24), (.5, .4), (.3, .32), (.18, .1)]
    width = (.85, 1., .94)[index%3]
    color = LEAVES[(index+side)%3]
    cutout('Coriander leaf', [(x*side*width, y) for x, y in outline], 0, .12, color, parent, .033)
    tube('Leaf rib', [(side*x*width, y, .115) for x, y in ((0, -.52), (.76, -.1), (1.53, .25))],
         .035, STEM, parent)


def coriander(index, parent=None, *, garnish=False):
    root = group('Coriander sprig' if garnish else 'Cut coriander', parent=parent)
    root['body'] = root.name
    for side in (-1, 1):
        _leaf(root, side, index)
    y = PITCH*.49
    tube('Leaf stalk', [(0, -1.65 if garnish else -y, .069), (0, y, .069)], .069, STEM, root)
    if garnish:
        top = group('Terminal leaflet', (0, .52, .015), root)
        top.rotation_euler.z = 1.41
        _leaf(top, 1, index+1)
    return root
