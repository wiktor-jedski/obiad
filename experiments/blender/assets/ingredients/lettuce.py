"""Cupped lettuce blades split along matching ragged boundaries into six bites."""

import numpy as np
from mathutils import Vector

from assets.ingredients.cabbage import AXIS_Z, LEAVES, _mix, _sheet, _tint
from core.materials import linear

COUNT = 10


def lettuce(parent, material, index, section=None):
    """Use the same closed, vein-coloured tissue as napa on a shorter, rounder blade."""
    if section is None:
        t, u = np.mgrid[0:1:49j, -1:1:33j]
    else:
        row, side = divmod(section, 2)
        t, u = np.mgrid[0:1:17j, 0:1:17j]
        t, u = (t+row)/3, u+side-1
    # Both sides of a tear evaluate the same two-dimensional displacement field.
    t, u = (t+.015*np.sin(29*u+index)*np.sin(np.pi*t),
            u+.047*np.sin(93*t+index)*(1-u*u))
    edge = np.abs(u)
    width = (1.26+4.22*np.sin(2.38*t))*np.sqrt(1-.99*t**10)
    ruffle = np.sin(52*t+2.6*u+index)+.52*np.cos(23*u+13*t-index)
    x = 14.8*(t-.5)+.28*edge*ruffle+.15*np.sin(4*u+index)
    y = width*u*(1+.085*edge*ruffle)+.25*np.sin(t*7+index)
    phase = x*1.33-1.42*edge-2.28*edge*edge+index
    veins = np.exp(-14*np.sin(phase)**2)*np.sin(np.pi*edge)
    rib = np.exp(-(u/(.29-.22*t))**2)
    half = .105+.085*rib+.034*veins
    mid = .48*(t-.48)**2+edge**2*(1.12+.37*ruffle)+.13*np.cos(1.38*x+index)
    z = mid-AXIS_Z+LEAVES[0].radius
    leaf, _ = _sheet(parent, 0, 'Butter lettuce', material, x, y, z, half)
    leaf['body'] = leaf.name
    green = ('#54a33d', '#70b63e', '#93c849', '#388e38', '#75ad34')[index%5]
    blade = _mix(np.array(linear('#d1e775')), np.array(linear(green)), 1.48*t+.36*edge+.09*ruffle)
    _tint(leaf, _mix(blade, np.array(linear('#ecf5ac')), .46*veins+rib*(1-.5*t)))
    if section is None:
        return leaf
    center = Vector((x.mean(), y.mean(), mid.mean()))
    for v in leaf.data.vertices:
        v.co -= center
    leaf.location = center
    return leaf
