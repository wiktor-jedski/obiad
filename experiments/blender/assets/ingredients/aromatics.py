"""Soft onion bed and diced vegetables. Garlic remains distinct from the dry seasoning."""

from enum import Enum

from core.primitives import box, cyl


class Dice(Enum):
    ONION = '#ffcc6f'
    GARLIC = '#ffe4a6'
    CARROT = '#e9812b'


def diced(parent, kind, loc, angle):
    piece = box('Diced aromatics', loc, (.85, .75, .66), kind.value, .13, parent, (0, 0, angle))
    piece['body'] = piece.name
    return piece


def soft_onion(parent):
    bed = cyl('Soft onion and pan juices', (0, 0, .91), 8.82, .78, '#ac6430', .16, parent, n=96)
    bed['role'] = 'soft'
    return bed
