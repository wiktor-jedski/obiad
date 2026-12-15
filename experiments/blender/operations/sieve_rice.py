"""Season and cook in a lined insert; slide whole grains down its wall into a braiser."""

from math import cos, pi, sin

import numpy as np
from mathutils import Matrix, Vector

from assets.appliances.hob import Heat
from assets.cookware.boiling_kettle import MESH_Z, RIM, kettle
from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.cookware.rice_sieve import rice_sieve
from assets.ingredients.cooked_grains import mound
from core.camera import camera
from core.materials import mat, tint, translucent
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.boil import rolling_boil
from effects.grain_motion import stir_grains
from effects.leaf_water import runoff
from effects.liquids import liquid
from effects.steam import steam
from operations.crostini import frame_camera
from operations.grain_pan import RAW
from operations.preheat import skillet_hob
from operations.spice_flight import sprinkle

YELLOW = ('#ffcb36', '#ffe589', '#e7a12d', '#ffdb5b')
RADIUS = 12.74
HEIGHT = 3.32
GRID = MESH_Z+.08


def rice_height(r):
    return FLOOR+HEIGHT*(1-.89*(r/RADIUS)**4)


def golden_rice(parent, *, base=FLOOR, cooking=False):
    pile = mound(parent, (0, 0, base), RADIUS, HEIGHT, YELLOW[2])
    grains = next(o for o in pile.children if o.name.startswith('Long grains'))
    packed = next(o for o in pile.children if o != grains)
    for i, color in enumerate(YELLOW):
        painted = tint(color, [(37, RAW[i]), (88, color)]) if cooking else mat(color)
        grains.data.materials[i] = painted
        if i == 2:
            packed.active_material = painted
    return pile, grains, packed


def _boiler(*, cooking):
    pan = kettle()
    skillet_hob(pan, Heat.MEDIUM)
    insert = group('Lift sieve')
    rice_sieve().parent = insert
    water = translucent('Cooking water', '#f7be30', .29)
    if cooking:
        color = water.node_tree.nodes['Principled BSDF'].inputs['Base Color']
        for f, shade in ((31, '#94d8eb'), (53, '#ffc83d'), (72, '#f7be30')):
            color.default_value = mat(shade).diffuse_color
            color.keyframe_insert(data_path='default_value', frame=f)
    column = liquid(cyl('Seasoned water', (0, 0, 0), 13.96, 1, water, parent=pan, n=96))
    top = group('Meniscus', parent=pan)
    for f in FRAMES:
        # 2 L plus rice displacement. The grains absorb part of this water.
        z = 4.36-.18*ease(f, 35, 100) if cooking else 4.18-1.6*ease(f, 2, 13)
        key(column, f, (0, 0, (z+.54)/2))
        scale_at(column, f, (1, 1, z-.54))
        key(top, f, (0, 0, z))
    if cooking:
        rolling_boil(top, 59, 105, color='#ffde65')
    for i in range(3):
        plume = steam(top, -6+6*i, 7, .07, 8, i)
        if cooking:
            scale_at(plume, 56, (0,)*3)
            scale_at(plume, 87, (1,)*3)
    return insert


def cook(view):
    insert = _boiler(cooking=True)
    _, grains, packed = golden_rice(insert, base=GRID, cooking=True)
    for obj in (grains, packed):
        obj.shape_key_add(name='Tender')
        dry = obj.shape_key_add(name='Dry')
        for v in dry.data:
            v.co.z *= .39
        for f, value in ((42, 1), (102, 0)):
            dry.value = value
            dry.keyframe_insert(data_path='value', frame=f)
    stir_grains(grains, 66, 104, turns=.31)
    sprinkle('Salt', '#fffef3', 13, (-4.2, 5.3, 4.3), 18, dose=1.5)
    sprinkle('Turmeric', '#ffad03', 35, (1.7, -3.2, 4.3), 18)
    sprinkle('Curry', '#b35412', 57, (3.4, 1, 4.21), 18)
    camera((0, 0, 8.86), 59, 51 if view == 'main' else 64, 10)


def _travel(grains, poses, target_x):
    # Track each kernel's centre, keeping its length constant even at the lip.
    coords = np.empty((len(grains.data.vertices)//24, 24, 3), dtype=np.float32)
    grains.data.vertices.foreach_get('co', coords.ravel())
    centres = coords.mean(axis=1)
    kernels = coords-centres[:, None]
    x, y = centres[:, 0], centres[:, 1]
    leave = 52+31*(x+RADIUS)/(2*RADIUS)
    lanes = y*.52
    wall = np.sqrt(13**2-lanes**2)
    end = centres.copy()
    end[:, 0] += target_x
    end[:, 2] += FLOOR
    grains.parent = None
    grains['role'] = 'soft'
    grains.shape_key_add(name='Loose grains')
    frames = list(range(1, 44, 3))+list(range(44, 95, 2))+[96]
    for i, f in enumerate(frames):
        loc, rotation = poses[f]
        slope = np.clip((f-37)/(leave-43), 0, 1)
        lip = np.clip((f-leave+6)/6, 0, 1)
        p = centres.copy()
        p[:, 0] += (-wall-x)*slope
        p[:, 1] += (lanes-y)*slope
        p[:, 2] += GRID
        p[:, 2] += (RIM+.61-p[:, 2])*lip
        p = p@np.asarray(rotation).T+np.asarray(loc)
        t = np.clip((f-leave)/10, 0, 1)
        p[:, :2] += (end[:, :2]-p[:, :2])*t[:, None]
        p[:, 2] += (end[:, 2]-p[:, 2])*t*t
        shape = grains.shape_key_add(name=f'Drain {f}')
        shape.data.foreach_set('co', (kernels+p[:, None]).astype(np.float32).ravel())
        for frame, value in ((frames[max(0, i-1)], 0), (f, 1), (frames[min(i+1, len(frames)-1)], 0)):
            shape.value = 1 if frame == f else value
            shape.keyframe_insert(data_path='value', frame=frame)


def drain(view):
    insert = _boiler(cooking=False)
    target = dutch_oven()
    target.location.x = -38
    _, grains, packed = golden_rice(insert, base=GRID)
    _, cover, base = golden_rice(target)
    # The loose course itself travels; only the underlying packed mass builds up.
    import bpy
    bpy.data.objects.remove(cover, do_unlink=True)
    poses = {}
    cam = camera((0, 0, 0), 60)
    for f in FRAMES:
        lift = ease(f, 2, 23)
        reach = ease(f, 31, 52)
        back = ease(f, 87, 105)
        angle = -1.72*(reach-back)
        rot = Matrix.Rotation(angle, 3, 'Y')
        rest = Vector((0, 0, 21*lift))
        edge = Vector((-33, 0, 15.4))
        loc = rest.lerp(edge-rot@Vector((-13.46, 0, RIM)), reach-back)
        loc.z += 7*sin(pi*(reach-back))
        key(insert, f, loc, (0, angle, 0))
        poses[f] = loc, rot
        remaining = 1-ease(f, 37, 68)
        key(packed, f, (-11.91*(1-remaining), 0, 0))
        scale_at(packed, f, (remaining, remaining**.5, remaining))
        fill = ease(f, 63, 94)
        scale_at(base, f, (fill**.34, fill**.34, fill))
        shift = ease(f, 24, 52)
        frame_camera(cam, f, (-19-3*shift, 0, 8+11*lift+4*shift-6*back),
                     84+5*lift, (45-18*lift+15*back) if view == 'main' else 56, 9)
    hidden_at(packed, 67, False)
    hidden_at(packed, 68, True)
    for i in range(7):
        path = {f: (9*cos(i*2.4), 9*sin(i*2.4), p[0].z+MESH_Z-.19) for f, p in poses.items()}
        runoff(path, 11+i, 31+i)
    _travel(grains, poses, target.location.x)
