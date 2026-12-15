"""Fold cream and mustard, pickles and the reserved sear into hot mushroom stock."""

from math import cos, pi, sin

import bpy
from mathutils import Euler, Vector

from assets.appliances.hob import Heat
from assets.cookware.salad_bowl import FLOOR
from assets.ingredients.gherkin import stick
from assets.ingredients.tenderloin import SEARED, strip
from core.materials import tint
from core.motion import ease, key, scale_at
from core.palette import SOUR_CREAM
from core.primitives import group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, set_level
from effects.simmer import simmer, swirl
from effects.steam import steam
from operations.pan_drippings import first_spill, juice_head
from operations.pour import flow, tip_angles
from operations.saute_slices import STOCK, STOCK_Z, sauce, station, vegetables
from operations.skimmer_batches import JUICE, resting_beef
from operations.slide import slide
from operations.spice_mix import add_spoonful, small_pour
from operations.stir_fry import feed_board, stir_layer, sweep

CREAMY = '#d9884d'
LEVEL = 2.19
FOLD = 2.84


def _level(f):
    return STOCK_Z+.39*ease(f, 11, 25)+.25*ease(f, 58, 81)


def _pickles(food, adding):
    if adding:
        poses = feed_board(food, 35, 44, travel=8.39, height=15.48, approach=21)
    for i, (x, y) in enumerate(((-9, -5.76), (-6, -1), (-6.5, 3.8), (-4, 9.84),
                                (5.6, -8.73), (3.3, -3.1), (6.4, 1.31), (7.4, 6.62))):
        row, col = divmod(i, 4)
        piece = group('Pickled cucumber', parent=food)
        piece['role'] = 'soft'
        stick(1+i%3, piece)
        turn = sin(i+.45)*1.5
        if adding:
            release = 34+row*9+col%2
            slide(piece, poses, release, 3.5+row*6.86, (col-1.5)*2.52, .015, 0,
                  (x, y, 1.08), turn, 3.41)
            scale_at(piece, release+10, (1,)*3)
        key(piece, 82, (x, y, 1.42), (0, 0, turn))
        scale_at(piece, 82, (1, .94, .81))


def _tip_beef(bowl):
    cavity = list(bpy.data.objects[bowl['wall']]['cavity'])
    r, h = cavity[-1]
    plane = horizontal_cut('Reserved juices', [(0, FLOOR), *cavity, (0, h)], JUICE, bowl)
    profile = [(a, z-h) for a, z in cavity]
    contact = first_spill(profile, 59)
    angles = tip_angles(profile, 53, 70, contact)

    def lip(f):
        return (-1.24-11.65*ease(f, 59, 74), 0, 12.51)

    poses = {}
    for f in FRAMES:
        u, v = ease(f, 38, 53), ease(f, 75, 89)
        a = angles.get(f, contact*u if f < 53 else pi/2*(1-v))
        x, y, z = lip(f)
        origin = Vector((x-r*cos(a)-h*sin(a)-50*(1-u+v), y-35*(1-u+v), z+r*sin(a)-h*cos(a)))
        key(bowl, f, origin, (0, a, 0))
        head = juice_head(profile, a, 59, h) if f < 53 else 0
        set_level(plane, f, z-head if f < 70 else -2)
        poses[f] = origin, a
    flow('Reserved juice stream', JUICE, lip, 3.42, _level, .66, angles, 5)
    return poses


def _return_strips(food, adding):
    if adding:
        bowl = resting_beef()
        poses = _tip_beef(bowl)
        pieces = sorted((o for o in bowl.children if o.name.startswith('Beef strip')),
                        key=lambda o: (o.location.x, o.location.y))
    for i in range(12):
        batch, lane = divmod(i, 4)
        dest = Vector(((batch-1)*6.51+.23*cos(i*4), (lane-1.5)*5.54, 1.39))
        yaw = .37*sin(i*2.7)
        if not adding:
            meat = strip(i, SEARED, food)
            meat['body'] = meat.name
            meat['inside'] = food['wall']
            meat.location = dest
            meat.rotation_euler.z = yaw
            continue
        meat = pieces[i]
        x, y, _ = meat.location
        meat.parent = food
        meat['inside'] = food['wall']
        release = 74-6*batch
        # Tip up the wall only after the row in front has gone over the lip.
        for half in range(2, 2*release+1):
            f = half/2
            if half%2 and f < release-7:
                continue
            origin, tilt = poses[int(f)]
            if half%2:
                following, next_tilt = poses[int(f)+1]
                origin = origin.lerp(following, .5)
                tilt = (tilt+next_tilt)/2
            advance = ease(f, release-12, release-6)
            roll = ease(f, release-6, release-3)
            slide_out = ease(f, release-3, release)
            along = x+(6.5-x)*advance+3.18*roll+2.42*slide_out
            z = FLOOR+.024+2.52*sin(1.31*roll)+6.74*slide_out
            p = origin+Euler((0, tilt, 0)).to_matrix() @ Vector((along, y, z))
            key(meat, f, p, (0, tilt-1.31*roll, 0))
        for j in range(1, 9):
            u = j/8
            pos = p.lerp(dest, u)
            pos.z = p.z+(dest.z-p.z)*(.25*u+.75*u*u)
            key(meat, release+j, pos, (0, (tilt-1.31)*(1-u), yaw*u))


def _finish(view, *, adding):
    pan = station(view, Heat.LOW)
    food = group('Stroganoff', parent=pan)
    food['wall'] = pan['wall']
    layer = group('Braised mushrooms', parent=food)
    vegetables(layer)
    if adding:
        for f in FRAMES:
            key(layer, f, (0, 0, .34+_level(f)-STOCK_Z))
        small_pour('Cream', SOUR_CREAM, (-3.86, 0, 12.89), _level, 6, 20, height=3.41)
        add_spoonful(food, 'Dijon mustard', '#e3b63c', 3.9, -.93, 19, 1.94, 92)
        stir_layer(food, 83, 98, FOLD)
        sweep(pan, 83, 98, FOLD, depth=1.36)
        key(bpy.data.objects['Wooden turner'], 62, (-.14, 28, 33))
        color = tint(CREAMY, [(17, STOCK), (43, '#c46732'), (98, CREAMY)])
        surface = sauce(pan, 'Creamy sauce', color, _level)
        for i in range(3):
            swirl(surface, i)
    else:
        layer.location.z = .34+LEVEL-STOCK_Z
        food.rotation_euler.z = FOLD
        surface = sauce(pan, 'Creamy sauce', CREAMY, lambda f: LEVEL-.13*ease(f, 25, 99))
        for x in (-5.85, 6.73):
            simmer(group('Gentle heat', (x, .72, 0), surface), gentle=True)
    _pickles(food, adding)
    _return_strips(food, adding)
    for x in (-7.12, -2.35, 5.84):
        steam(surface, x, 4.26, 0, 9.37, x)


def fold_in(view):
    _finish(view, adding=True)
    # The far lip rises 28 cm above the projected pan centre during the return.
    camera = bpy.context.scene.camera
    origin = camera.location.copy()
    up = camera.rotation_euler.to_matrix() @ Vector((0, 7, 0))
    for f, u in ((34, 0), (52, 1), (76, 1), (95, 0)):
        key(camera, f, origin+u*up)
        camera.data.ortho_scale = 63+13*u
        camera.data.keyframe_insert('ortho_scale', frame=f)


def gentle_heat(view):
    _finish(view, adding=False)
    camera = bpy.context.scene.camera
    origin = camera.location.copy()
    # Follow the convection of the stock as the sauce thickens.
    vegetables = bpy.data.objects['Braised mushrooms']
    for f in FRAMES:
        push = ease(f, 4, 101)
        key(vegetables, f, (.31*sin(f*.081), .23*sin(f*.11),
                            .34+LEVEL-STOCK_Z-.13*push+.033*sin(.22*f)))
        key(camera, f, origin+Vector((-4.52*push, 0, -.77*push)))
        camera.data.ortho_scale = 63-(9.5 if view == 'main' else 8)*push
        camera.data.keyframe_insert('ortho_scale', frame=f)
