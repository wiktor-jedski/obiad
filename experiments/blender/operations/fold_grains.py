"""Fold three equal portions together. Two are lentils; the near portion is rice."""

from math import cos, pi, sin, tau

import numpy as np

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.lentils import lentils
from assets.ingredients.rice import rice_surface
from core.camera import camera
from core.materials import tint
from core.motion import ease
from core.primitives import mesh
from effects.steam import steam
from operations.spoon_work import stirring_spoon

RADIUS = 10.02
PORTION = 4.56
CENTRES = [(5.32*cos(a), 5.32*sin(a)) for a in (-pi/2, pi/6, 5*pi/6)]


def _surface(x, y, t):
    # The initial mounds and the settled serving have equal integrated
    # volume. A moving crease marks where the paddle folds the food over.
    raw = np.zeros_like(x)
    for cx, cy in CENTRES:
        q = ((x-cx)**2+(y-cy)**2)/PORTION**2
        raw += 4.58*np.maximum(0, 1-q*q)
    r2 = (x*x+y*y)/RADIUS**2
    cooked = 4.58*3*(PORTION/RADIUS)**2*np.maximum(0, 1-r2**2)
    angle = np.arctan2(y, x)-tau*t*2+.2
    crest = .52*sin(pi*t)*np.sin(2*angle)*np.exp(-6*(r2-.43)**2)
    # Keep the flat well visible between the three spoonfuls until the
    # first sweep fills it. The edge seats on the stoneware, not above it.
    return FLOOR-.009+np.maximum(0, raw*(1-t)+cooked*t+crest)


def _loft(bowl_body, mixing):
    n, rings = 96, 25
    a = np.arange(n)*tau/n
    r = np.linspace(0, RADIUS, rings+1)[1:, None]
    x = np.r_[0, (r*np.cos(a)).ravel()]
    y = np.r_[0, (r*np.sin(a)).ravel()]
    z = _surface(x, y, 0 if mixing else 1)
    faces = [(0, 1+j, 1+(j+1)%n) for j in range(n)]
    for i in range(1, rings):
        for j in range(n):
            b = 1+n*(i-1)
            u, v = b+j, b+(j+1)%n
            faces.append((u, u+n, v+n, v))
    obj = mesh('Folded grains', np.column_stack((x, y, z)), faces, '#a97d46', parent=bowl_body, smooth=True)
    obj['role'] = 'soft'
    if mixing:
        obj.data.materials.append(tint('#a97d46', [(10, '#fbe5be'), (93, '#a97d46')]))
        for face in obj.data.polygons:
            if face.center.y < -.57*abs(face.center.x):
                face.material_index = 1
    return obj, x, y


def _grains(parent, index):
    # Carry every kernel as a unit. The outer half of each scoop turns less
    # than the middle, so the two colours interleave instead of spinning together.
    if index:
        part = lentils(parent, PORTION-.24, 288, lambda _: 0)
        vertices = 40
    else:
        part = rice_surface(parent, PORTION-.27, 431, lambda _: 0)
        vertices = 24
    part['role'] = 'soft'
    points = np.empty((len(part.data.vertices), 3), dtype=np.float32)
    part.data.vertices.foreach_get('co', points.ravel())
    pieces = points.reshape(-1, vertices, 3)
    centres = pieces.mean(axis=1)
    pieces[:, :, :2] -= centres[:, None, :2]
    cx, cy = CENTRES[index]
    x = centres[:, 0]+cx
    y = centres[:, 1]+cy
    r, a = np.hypot(x, y), np.arctan2(y, x)
    rng = np.random.default_rng(140+index)
    sweep = 11.6-.81*r+rng.uniform(-2.01, 2.01, len(r))
    # Equal-area redistribution fills gaps between the three spoonfuls.
    end_r = (RADIUS-.38)*np.sqrt((np.argsort(np.argsort(r))+.5)/len(r))

    def pose(t):
        s = r+(end_r-r)*t
        x = s*np.cos(a+sweep*t)
        y = s*np.sin(a+sweep*t)
        z = _surface(x, y, t)
        centres[:, 0], centres[:, 1], centres[:, 2] = x, y, z+.013
        return (pieces+centres[:, None]).ravel()

    return part, pose


def _animate(obj, pose, mixing):
    obj.data.vertices.foreach_set('co', pose(0 if mixing else 1))
    obj.data.update()
    if not mixing:
        return
    obj.shape_key_add(name='Measured out')
    # The seeds cross steep slope changes in a single frame. Sampling only
    # at coarse paddle intervals cuts the corners and leaves grains airborne.
    for f in range(11, 99):
        shape = obj.shape_key_add(name=f'Fold {f}')
        shape.data.foreach_set('co', pose(ease(f, 10, 98)))
        for k, v in ((f-1, 0), (f, 1), (f+1, 0)):
            if k <= 98:
                shape.value = v
                shape.keyframe_insert('value', frame=k)


def portions(*, mixing=False):
    shell = bowl()
    dish = shell.parent
    dish['wall'] = shell.name
    base, x, y = _loft(dish, mixing)
    _animate(base, lambda t: np.column_stack((x, y, _surface(x, y, t))).astype(np.float32).ravel(), mixing)
    contents = [base]
    for i in range(3):
        part, pose = _grains(dish, i)
        _animate(part, pose, mixing)
        contents.append(part)
    for x0 in (-4.2, 4.2):
        steam(dish, x0, 4.3, 3.17, 7.62, x0)
    return contents


def fold(view):
    portions(mixing=True)
    stirring_spoon(10, 98, height=3.34, path=(5.18, 5.3), turns=2)
    camera((0, -.2, 5.21), 44, 58 if view == 'main' else 72)
