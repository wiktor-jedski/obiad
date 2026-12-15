"""Overlapping pastry pieces with fine pleats, rising sides and turned-under edges."""

from math import tau

import numpy as np

from core.primitives import mesh

SHEETS = 6
BASE = .98
RAW = ('#f8e1ae', '#ffedca', '#edd094')
BLOND = ('#f3bb64', '#ffd382', '#df923f')
GOLDEN = ('#ce6c22', '#ec9e43', '#ad5318')
U, S = np.meshgrid(np.linspace(-1, 1, 49), np.r_[np.linspace(.025, 10, 10),
                                                np.linspace(10.3, 14, 11),
                                                np.linspace(14.21, 15.68, 8)])


def pastry_pose(index, pressed, tuck, lift):
    """The outer 1.68 cm turns back on itself while the floor stays seated."""
    angle = index*tau/SHEETS+U*(1.135+.025*np.cos(S+index))
    side = np.clip((S-10)/4, 0, 1)
    cuff = np.maximum(0, S-14)
    pleat = np.sin(28*angle+index)+.36*np.sin(47*angle+index*.8)
    lip = .38*np.cos(8*angle+index)+.22*pleat+.34*U**4
    # Turn up and over the steel rim; the shorter arc would sweep through it.
    edge = -.28+2.01*tuck+.67*tuck*cuff+tau*(1-tuck)
    r = np.minimum(S, 10)+side*(1.56-.075*index-.24*pleat)+cuff*np.cos(edge)
    z = .49+.086*index+side*(3.92+lip)+cuff*np.sin(-edge)
    z += 1.7*side*tuck*(1-tuck)
    z += .032*np.sin(S*2.7+angle*4)*np.minimum(1, S/5)
    z += .48*np.sin(5*U+index)*(1-pressed)+lift
    r += (1-pressed)*(S-r)
    return np.dstack((r*np.cos(angle), r*np.sin(angle), z))


def pastry_sheet(pan, points, color):
    h, w = U.shape
    faces = [(j, j+1, j+w+1, j+w) for j in range((h-1)*w) if (j+1)%w]
    sheet = mesh('Phyllo sheet', points.reshape(-1, 3), faces, color, parent=pan, smooth=True)
    sheet['role'] = 'soft'
    hem = sheet.modifiers.new('Paper layers', 'SOLIDIFY')
    hem.thickness, hem.offset = .072, 0
    return sheet
