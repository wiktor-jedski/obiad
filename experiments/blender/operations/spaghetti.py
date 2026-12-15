"""Salt, cook and drain long pasta with a full-depth lift-out colander."""

from math import cos, pi, sin, tau

import numpy as np
from mathutils import Euler, Vector

from assets.appliances.hob import Heat, hob
from assets.cookware.pasta_pot import GRID, HEIGHT, RADIUS, WIRE, boiler, colander
from assets.ingredients.spaghetti import GOLD, paths, portion, strands, vertices
from assets.utensils.transfer import grain_scoop
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.simmer import simmer
from operations.boil import water_surface
from operations.crostini import frame_camera
from operations.seasoning import shake
from operations.slide import slide

WATER = 3.5
COOKED = WATER+1.02
DEPTH = 5.1
FLOAT = COOKED-DEPTH+.27
NEST = 10.44


def kettle(level, *, start=-7, stop=103):
    pan = boiler()
    plate = hob(pan, Heat.MEDIUM)
    plate.location.z -= .16
    insert = colander()
    insert.location.z = GRID
    surface = water_surface(pan, level, start=start, stop=stop)
    # The enamel-pot meniscus and bubbles span a wider diameter here.
    spread = (RADIUS-.08)/(9-.04)
    column = next(c for c in pan.children if c.name == 'Boiling water')
    for f in FRAMES:
        scale_at(column, f, (spread, spread, level(f)-pan['floor']-.03))
    surface.scale = spread, spread, 1
    return pan, insert, surface


def salt_water(view):
    pan, _, surface = kettle(lambda f: WATER, start=60)
    simmer(surface, gentle=True)
    shake(pan, [], pepper=False, level=WATER, first=37, duration=19)
    camera((2.3, 0, 3.15), 52, 43 if view == 'main' else 63, 5)


def _soften(nest, grams, start, end):
    """Bend each rod into its final arcs. Trade horizontal for vertical length."""
    lines = paths(NEST, DEPTH, grams)
    color = tint(GOLD, [(start, '#edab36'), (end, GOLD)])
    obj = strands(nest, lines, color)
    obj.shape_key_add(name='Cooked')
    count = len(lines)
    i = np.arange(count)[:, None]
    r = np.sqrt((i+.5)/count)
    bundle = r*np.concatenate((np.cos(i*2.4), np.sin(i*2.4)), 1)
    d = np.diff(lines, axis=1)
    lengths = np.linalg.norm(d, axis=2)
    for k in range(12):
        bend = k/12
        scale = sin(pi*.5*bend)
        p = lines.copy()
        p[:, :, :2] = scale*lines[:, :, :2]+(1-scale)*bundle[:, None, :]*(2.7+6*sin(pi*bend))
        dz = np.sqrt(np.maximum(0, lengths**2*(1-scale**2)+d[:, :, 2]**2*scale**2))
        dz += (d[:, :, 2]-abs(d[:, :, 2]))*bend**5
        p[:, :, 2] = np.concatenate((np.zeros((count, 1)), dz.cumsum(axis=1)), 1)
        p[:, :, 2] += lines[:, :1, 2]*bend-5.8*sin(pi*bend)
        p[:, :, 2] -= np.minimum(0, p[:, :, 2].min(axis=1, keepdims=True)+5.91)
        assert np.linalg.norm(p[:, :, :2], axis=-1).max() < WIRE-.3
        shape = obj.shape_key_add(name=f'Bend {k}')
        shape.data.foreach_set('co', vertices(p, .128+.052*bend).astype('f').ravel())
        period = (end-start)/12
        for offset, w in ((-1, 0), (0, 1), (1, 0)):
            if not k and offset < 0:
                continue
            shape.value = w
            shape.keyframe_insert('value', frame=start+(k+offset)*period)


def peas(parent, z, *, adding=False):
    if adding:
        scoop = grain_scoop()
        poses = {}
        for f in FRAMES:
            reach, leave = ease(f, 56, 70), ease(f, 87, 104)
            lip = Vector((3.91+43*(1-reach+leave), 0, 12.02))
            tilt = .53*reach-.4*leave
            poses[f] = lip, tilt
            key(scoop, f, lip, (0, -tilt, 0))
    for i in range(18):
        row, col = divmod(i, 6)
        x = -6.68+2.55*col+.49*sin(2*i)
        y = 4.12*(row-1)+.64*cos(4*i)
        seed = ball('Green pea', (x, y, z), (.48, .47, .46), ('#76b436', '#8dc539')[i%2], parent)
        seed['body'] = seed.name
        if adding:
            seed['inside'] = parent['wall']
            slide(seed, poses, 72+3*col, .87+1.37*col, 1.75*(row-1), .48, 0,
                  (x, y, z), i, .57)


def cook(view, *, grams, salted=False, with_peas=False):
    start = 46 if salted else 16
    done = start+(46 if with_peas else 54)
    pan, _, _ = kettle(lambda f: WATER+(COOKED-WATER)*ease(f, start-7, done))
    if salted:
        shake(pan, [], pepper=False, level=WATER, first=16, duration=13)
    bundle = group('From dry to al dente')
    _soften(bundle, grams, start, done)
    if with_peas:
        peas(pan, COOKED-.12, adding=True)
    cam = camera((0, 0, 6), 62)
    for f in FRAMES:
        drop = ease(f, start-14, start+4)
        key(bundle, f, (-6.2*(1-drop), 0, FLOAT+11*(1-drop)),
            (0, -.21*(1-drop), .64*ease(f, start, 105)))
        high = view == 'high'
        close = ease(f, start+5, done+6)
        frame_camera(cam, f, (1.7, 0, 11-8*close), (62 if high else 75)-(12 if high else 23)*close,
                     (64 if high else 43)+9*close, 5)


def lift(basket, start, end):
    track = {}
    for f in range(start, end+1):
        t = ease(f, start, end)
        z = GRID+(14.42-GRID)*t
        key(basket, f, (0, 0, z))
        track[f] = z
    span = end-start
    for i in range(8):
        r, a = 6.75+.94*sin(i), i*tau/8
        edge = {f: (r*cos(a), r*sin(a), z-.21) for f, z in track.items()}
        runoff(edge, start+round(.54*span)+i%3, end-i%4)
    return track


def drain(view, *, grams):
    _, basket, _ = kettle(lambda f: COOKED-1.6*ease(f, 35, 67), stop=30)
    nest = portion(None, (0, 0, FLOAT), radius=NEST, height=DEPTH, grams=grams)
    track = lift(basket, 7, 93)
    cam = camera((0, 0, 7), 62)
    for f, z in track.items():
        key(nest, f, (0, 0, max(FLOAT, z)))
        t = ease(f, 22, 89)
        frame_camera(cam, f, (0, 0, 3.2+9.3*t), 52+23*t, (64 if view == 'high' else 48)-15*t, -7)


def empty(basket, nest, loc, start, end, height, *, origin=(-9, 0, 9), topping=None, exit_x=-36):
    """Rotate the colander over the destination and let the loose coils slip free."""
    base = Vector(loc)
    for f in range(start, end+1):
        phase = (f-start)/(end-start)
        tilt = pi*ease(phase, 0, .61)
        rotate = Euler((0, tilt, 0)).to_matrix()
        rise = min(1., tilt/(pi/2))
        x = origin[0]*cos(tilt/2)-5*sin(tilt)
        z = origin[2]+(HEIGHT+2)*rise+3.46*sin(tilt)
        centre = base+Vector((x, origin[1]*(1-rise), z))
        leave = ease(phase, .76, 1)
        key(basket, f, centre+Vector((exit_x*leave, 0, 5*leave)), (0, tilt, 0))
        drop = max(0, (phase-.38)/.46)
        offset = min(z-height, (z-height)*drop**2)
        start_co = centre+rotate @ Vector((.66*sin(tilt), 0, height+offset))
        key(nest, f, start_co, (0, tilt-pi, 0))
        if topping:
            piece, level = topping
            descent = min(1., drop**2)
            point = centre+rotate @ Vector((0, 0, level+(z-2*level)*descent))
            key(piece, f, point, (0, tilt, 0))


def tip(parent, loc, start, end, *, radius=9, height=5, grams=450, color=None, exit_x=-36):
    basket = group('Tip over the dish')
    insert = colander()
    insert.parent = basket
    insert.rotation_euler.z = pi/2
    nest = portion(parent, loc, radius=radius, height=height, grams=grams, color=color)
    empty(basket, nest, loc, start, end, height, exit_x=exit_x)
    return nest
