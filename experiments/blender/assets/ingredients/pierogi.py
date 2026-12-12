"""A 72 mm wrapper; the spine, puffed pocket and hand-pinched double lip."""

from math import pi

import numpy as np

from core.materials import finish, mat
from core.primitives import lathe, mesh

RADIUS = 3.6
THICKNESS = .18
CRIMPS = 18
DOUGH = '#ffdb91'


def pastry(*, cooked=False):
    return finish('Boiled pastry' if cooked else 'Pasta dough',
                  '#ffe4b1' if cooked else DOUGH, .32 if cooked else .69)


# Cross-sections run from the spine out to the lip. More samples around the
# rolled edges than across the crown. The spine is at y=0 before centring.
STATIONS = np.array((0, .009, .034, .084, .16, .26, .36, .46, .56, .64, .70,
                     .75, .79, .82, .86, .9, .945, .975, .992, 1))
ANGLES = np.linspace(.016, pi-.016, 6*CRIMPS+1)[:, None]


def pocket(sealed):
    """Matching outside faces of the lower and upper folds. sealed is 0–1 per rib."""
    x, reach = -RADIUS*np.cos(ANGLES), RADIUS*np.sin(ANGLES)
    t = STATIONS
    # Shape the pocket inside the press track. A flattened back bulges into a
    # rounded shoulder; it drops away before the seam all around the curve.
    rho = np.hypot(x, t*reach)
    shoulder = np.clip((2.99-rho)/.66, 0, 1)
    shoulder = shoulder*shoulder*(3-2*shoulder)
    cap = np.sqrt(np.clip(1-(x/3.18)**2, 0, 1))
    puff = cap*shoulder*np.sqrt(np.maximum(0, 1-((t-.36)/.47)**2))
    puff *= 1+.017*np.sin(4*x+7*t)+.014*np.cos(8*x-6*t)
    flange = np.clip((rho-2.85)/.48, 0, 1)
    ridge = (.5+.5*np.cos(2*CRIMPS*ANGLES + 2.7*(1-t)))**1.25
    pressing = sealed*flange
    dx = pressing*(ridge-.5)*.11*np.sin(ANGLES)**2
    outside = np.stack(((RADIUS+dx)*-np.cos(ANGLES),
                        -(RADIUS+dx)*np.sin(ANGLES)*t), axis=-1)
    bottom = .06*np.clip((t-.95)/.05, 0, 1)**2
    bottom = np.broadcast_to(bottom, puff.shape).copy()
    top = .42+1.35*puff+pressing*(.25*ridge-.218)*np.minimum(1, reach/.85)
    top -= bottom
    # The first rings turn the fold through 180 degrees, not a sharp crease.
    top[:, :4] *= (0, .31, .68, .92)
    return outside, bottom, top


def strip(name, rings, material, loc, parent):
    """Cap a strip of profiles with narrow softly rounded tips."""
    rows, n, _ = rings.shape
    end = (rows-1)*n
    faces = [(i+j, i+(j+1)%n, i+(j+1)%n+n, i+j+n) for i in range(0, end, n) for j in range(n)]
    faces.extend((tuple(range(n)), tuple(range(end, end+n))))
    return mesh(name, rings.reshape(-1, 3), faces, material, loc, parent, smooth=True)


def closed_rings(sealed=1):
    xy, bottom, top = pocket(sealed)
    # The slight recess between the two rounded beads disappears under pressure.
    rim = xy[:, -1:, :]
    groove = rim.copy()
    groove[:, :, 1] *= .965+.029*sealed
    edge = bottom[:, -1:]+(top[:, -1:]-bottom[:, -1:])*(.12, .5, .88)
    outline = np.concatenate((xy, rim, groove, rim, xy[:, :0:-1]), axis=1)
    heights = np.concatenate((bottom, edge, top[:, :0:-1]), axis=1)
    return np.dstack((outline, heights))


def pierogi(name, loc=(0, 0, 0), parent=None, *, cooked=False):
    """One editable crescent, arc toward −Y, origin at the centre of its footprint."""
    rings = closed_rings()
    rings[:, :, 1] += RADIUS/2
    return strip(name, rings, pastry(cooked=cooked), loc, parent)


def wrapper(name, loc=(0, 0, 0)):
    """A round with the same gauge and rolled cut edge as the open wrapper."""
    r = RADIUS
    return lathe(name, [(0, 0), (r-.1, 0), (r-.023, .017), (r, .049),
                        (r, .12), (r-.027, .159), (r-.096, THICKNESS), (0, THICKNESS)],
                 pastry(), loc, n=96)


def spoonful():
    """A teaspoon of mash, dotted with onion, curds and pepper."""
    # Soft broken curds share the same rotating surface as the mash.
    n, m = 60, 26
    z, a = np.mgrid[-1:1:complex(m+1), 0:1:complex(n+1)]
    z, a = z[:, :-1], 2*pi*a[:, :-1]
    h = np.sqrt(np.maximum(0, 1-z*z))
    radius = h*(1+.075*np.sin(7*a+4*z)+.039*np.cos(17*a-9*z)+.043*np.sin(38*z+4*a))
    x, y = 1.39*radius*np.cos(a), 1.25*radius*np.sin(a)
    height = .76*z+.75+h*(.07*np.cos(12*x+3*y)+.055*np.sin(16*y-2*x)+.04*np.sin(19*x+9*y))
    points = np.dstack((x, y, np.maximum(height, 0)))
    verts = np.vstack((points[0, 0], points[1:-1].reshape(-1, 3), points[-1, 0]))
    faces = [(0, 1+j, 1+(j+1)%n) for j in range(n)]
    faces.extend((1+i*n+j, 1+i*n+(j+1)%n, 1+(i+1)*n+(j+1)%n, 1+(i+1)*n+j)
                 for i in range(m-2) for j in range(n))
    faces.extend((len(verts)-1, len(verts)-1-n+j, len(verts)-1-n+(j+1)%n) for j in range(n))
    filling = mesh('Twaróg filling', verts, faces, '#f1d491', smooth=True)
    for shade in ('#fffaeb', '#cf9846', '#35241c'):
        filling.data.materials.append(mat(shade))
    rng = np.random.default_rng(1401)
    for i, size in ((1, 38), (2, 22), (3, 26)):
        for j in rng.integers(n, len(faces)-2*n, size):
            cluster = (0, 1, n, 1+n) if i == 1 else (0, 1) if i == 2 else (0,)
            for offset in cluster:
                filling.data.polygons[j+offset].material_index = i
    return filling
