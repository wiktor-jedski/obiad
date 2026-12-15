"""Dried pimento berries with a small persistent calyx."""

from math import cos, sin, tau

from core.primitives import ball, group


def berry(parent):
    root = group('Whole allspice', parent=parent)
    root['body'] = root.name
    ball('Allspice berry', (0, 0, .39), (.418, .422, .39), '#4a291b', root)
    for i in range(4):
        a = i*tau/4
        ball('Calyx', (.12*cos(a), .12*sin(a), .766), (.117, .11, .069), '#805238', root)
    return root
