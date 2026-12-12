"""Common cross sections for a bowl of flour, shaggy dough and kneaded portions."""

from math import pi

import numpy as np

from assets.ingredients.pierogi import pastry
from core.primitives import sections

LOAF_LENGTH = 21.6
PITCH = LOAF_LENGTH/4
BULK = np.linspace(-.9999, .9999, 77)[:, None]
PHASE = np.arange(64)*pi/32


def _soft_power(values, exponent):
    return np.sign(values)*np.abs(values)**exponent


def loaf(span=BULK, *, radii=(LOAF_LENGTH/2, 4.49), height=6.1, roughness=0, phase=PHASE):
    """A slightly irregular superellipsoid with a flat, supported underside."""
    r = (1-abs(span)**3)**.36
    x = np.broadcast_to(span*radii[0], (len(span), len(PHASE))).copy()
    y = radii[1]*r*_soft_power(np.cos(phase), .78)
    z = height*np.maximum(0, .88+r*_soft_power(np.sin(phase), .78))/1.88
    if roughness:
        x += .071*roughness*np.sin(y+z)
    y += .082*np.sin(1.37*x+.83*z)
    z *= 1+.013*np.cos(x-1.11*y)
    if roughness:
        bumps = (.27*np.sin(2.1*y+z)*np.cos(1.7*x-.94*z)+.17*np.sin(3.2*x-.82*y)
                 +.26*np.sin(x+z+1.23*y)+.084*np.sin(7.2*x-5.3*z+2*y))
        x += roughness*bumps*x/radii[0]
        y += roughness*bumps*y/radii[1]
        z += roughness*bumps*z/height
    return np.dstack((x, y, z))


def portion_grid(index, samples=20):
    # The same section appears on both sides of each parting line.
    high = 1-index*.5
    span = np.linspace(max(-.9999, high-.5), min(.9999, high), samples)[:, None]
    grid = loaf(span)
    grid[:, :, 0] -= (1.5-index)*PITCH
    return grid


def shaggy_dough():
    return loaf(radii=(6.97, 6.32), height=6.54, roughness=1)


def flour(*, stir=0, angle=0, wet=0, salt=0):
    """The level bed whorls around the spoon; it gathers inward as water is worked in."""
    r = np.sqrt(1-BULK**2)
    x = np.broadcast_to(BULK*10.08, (len(BULK), len(PHASE)))
    y = 10.08*r*_soft_power(np.cos(PHASE), .69)
    depth = np.hypot(x, y)/10.08
    arch = r*_soft_power(np.sin(PHASE), .51)
    t = np.minimum(1, np.maximum(0, (arch+.17)/.49))
    z = 1.99+np.clip(arch/.22, -1, 1)*1.056 + 1.21*arch**2*t
    z += t*(.07*np.cos(5*x+2*y)+.1*np.sin(1.83*y-3*x)+.12*np.cos(.93*x+1.42*y))
    # Upper-surface displacement; neither base nor rim is dragged up by the peaks.
    a = np.arctan2(y, x)-angle
    roll = .54*np.sin(2*a+12*depth)+.26*np.cos(3*a+9*depth)
    z += t*(stir*roll*np.sin(pi*depth)+wet*(.66*np.cos(y+2*x)+.51*np.sin(2*y-x)))
    z += t*salt*.74*np.exp(-.25*((x+1.6)**2+(y+.2)**2))
    return np.dstack((x, y, z))


def mass(name, grid, material=None):
    body = sections(name, grid, material or pastry(), None)
    body.data.shade_smooth()
    return body
