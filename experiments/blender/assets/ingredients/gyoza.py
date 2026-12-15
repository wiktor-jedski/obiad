"""Standing crescent. A flat foot, smooth back and pleated front flange."""

from math import pi

import numpy as np

from assets.ingredients.pierogi import (
    ANGLES,
    RADIUS,
    STATIONS,
    THICKNESS,
    pastry,
    strip,
)
from core.materials import tint

# Opposite edges of a single round, sharing the strip through its centre.
T = np.concatenate((-STATIONS[:0:-1], STATIONS))[None, :]
REACH = np.sin(ANGLES)


def fold(amount):
    """Turn both edges up around the filling; preserve a level strip underneath."""
    u = np.abs(T)
    x = -RADIUS*np.cos(ANGLES)
    span = REACH*RADIUS
    widths = np.interp(u, (0, .16, .26, .36, .46, .56, .64, .75, .82, .9, 1),
                       (0, .56, .89, 1.09, 1.13, 1.04, .81, .38, .11, 0, 0))
    height = np.interp(u, (0, .16, .26, .36, .46, .56, .64, .75, .82, .9, 1),
                       (0, 0, .012, .08, .19, .32, .43, .54, .61, .685, .77))
    arc = (.32-.99*(x/RADIUS)**2)*amount
    width = widths*REACH**1.54+THICKNESS*np.clip(u/.34, 0, 1)
    y = T*span*(1-amount)+np.sign(T)*width*amount+arc
    z = (.37+height*(span-.37/.77))*amount
    z *= np.minimum(1, height*19)
    z += amount*(1-amount)*2.11*span*u**2
    return np.stack((np.broadcast_to(x, y.shape), y, z), axis=2)


def sheet(amount):
    outer = fold(amount)
    inner = outer.copy()
    dy = np.gradient(outer[:, :, 1], axis=1)
    dz = np.gradient(outer[:, :, 2], axis=1)
    gauge = THICKNESS/np.hypot(dy, dz)
    inner[:, :, 1] -= dz*gauge
    inner[:, :, 2] += dy*gauge
    return np.concatenate((outer, inner[:, ::-1]), axis=1)


def pleats(progress, pinch=False):
    points = fold(1)
    x, y, z = points.transpose(2, 0, 1)
    front = np.clip((-T-.43)/.48, 0, 1)
    for i in range(7):
        done = np.clip(progress-i, 0, 1)
        if done == 0:
            break
        crease = x-(i-3)*.84+.42*(1+T)
        ridge = np.exp(-(crease/.201)**2)
        pull = np.exp(-(crease/.46)**2)
        pleat = front*done*REACH**.68
        gather = np.sin(pi*done) if pinch else 0
        y -= pleat*(.357*ridge+.56*gather*pull)
        z += pleat*(.16*ridge-.074*pull+.32*gather*pull)
        x += pleat*.16*pull
    return points


def gyoza(loc=(0, 0, 0), *, sear=(), hot=False):
    item = strip('Pleated dumpling', pleats(7), pastry(cooked=hot), loc, None)
    if sear:
        crust = tint('#ffdb91', [(f, '#b85b19' if ready else '#ffdb91') for f, ready in sear])
        item.data.materials.append(crust)
        for face in item.data.polygons:
            if face.center.z < .39:
                face.material_index = 1
    return item
