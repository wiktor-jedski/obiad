"""Layered onion dice and minced garlic for sautéing."""

from core.primitives import box, cutout, group

SOFT_PULP = '#edc274'
SOFT_PEEL = '#ca8948'


def onion_dice(parent=None, *, pulp=SOFT_PULP, peel=SOFT_PEEL):
    piece = group('Onion dice', parent=parent)
    piece['body'], piece['role'] = piece.name, 'soft'
    points = [(-.81, -.46), (-.53, -.68), (.62, -.57), (.79, .41), (.1, .62), (-.84, .49)]
    cutout('Onion flesh', points, -.56, .56, pulp, piece, .132)
    outer = [(x, y-.21) for x, y in points[3:]]
    cutout('Onion layers', points[3:]+list(reversed(outer)), -.49, .6, peel, piece, .062)
    return piece


def minced_garlic(parent=None):
    return box('Minced garlic', (0, 0, 0), (1, .74, .65), '#ffe4a6', .13, parent)
