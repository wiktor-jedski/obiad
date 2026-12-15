"""A measured pat of soft butter, centred on its location."""

from core.primitives import box

GOLD = '#fabc37'


def pat(parent, loc, size):
    butter = box('Butter pat', loc, size, '#ffe780', min(size)*.13, parent)
    butter['role'] = 'soft'
    return butter
