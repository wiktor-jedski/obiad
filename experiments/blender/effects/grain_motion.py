"""Follow a paddle through a bed of grains. Move each grain about its centre."""

import numpy as np

from core.motion import ease, key


def grain_shape(grains, name, move):
    """Move the centres of whole rice grains without stretching their kernels."""
    grains.shape_key_add(name='Rest')
    shape = grains.shape_key_add(name=name)
    points = np.empty((len(shape.data)//24, 24, 3), dtype=np.float32)
    shape.data.foreach_get('co', points.ravel())
    centres = points.mean(axis=1)
    points -= centres[:, None]
    move(centres)
    points += centres[:, None]
    shape.data.foreach_set('co', points.ravel())
    return shape


def stir_grains(grains, start, end, *, turns=1, pulse=None, vertices=24):
    """The inside travels further; a shallow ridge follows each stroke."""
    coords = np.empty((len(grains.data.vertices), 3), dtype=np.float32)
    grains.data.vertices.foreach_get('co', coords.ravel())
    seeds = coords.reshape((-1, vertices, 3))
    centres = seeds.mean(axis=1)
    x, y = centres[:, 0], centres[:, 1]
    r, a = np.hypot(x, y), np.arctan2(y, x)
    grain = seeds-centres[:, None]
    scatter = np.random.default_rng(42).uniform(-.39, .39, len(r))/np.maximum(.68, r)
    grains.shape_key_add(name='Rest')
    frames = list(range(start, end, 5))+[end]
    for i, f in enumerate(frames):
        u = pulse(f) if pulse else ease(f, start, end)
        yaw = 2.45*turns*u
        key(grains, f, rot=(0, 0, yaw))
        if not i:
            continue
        shift = turns*u*(1.12-.19*r)+scatter*min(1, 4*u)
        b = a+shift
        wave = np.cos(b+yaw-6.283*turns*u+.2)
        moving = min(1., 8*u, 8*(1-u))
        ridge = moving*np.maximum(0, wave)**5*np.exp(-.14*(r-3.54)**2)
        shifted = centres.copy()
        shifted[:, 0] = (r+.28*ridge)*np.cos(b)
        shifted[:, 1] = (r+.28*ridge)*np.sin(b)
        shifted[:, 2] += .22*ridge
        shape = grains.shape_key_add(name=f'Fold {f}')
        shape.data.foreach_set('co', (grain+shifted[:, None]).ravel())
        shape.value = 0
        shape.keyframe_insert(data_path='value', frame=frames[i-1])
        shape.value = 1
        shape.keyframe_insert(data_path='value', frame=f)
        if f != end:
            shape.value = 0
            shape.keyframe_insert(data_path='value', frame=frames[i+1])
