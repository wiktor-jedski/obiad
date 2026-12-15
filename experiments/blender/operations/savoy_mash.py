"""Boil the peeled potatoes in a lift-out basket and finish with hot milk and greens."""

from math import cos, pi, sin

import bpy

from assets.appliances.hob import Heat, hob
from assets.cookware.basket import basket
from assets.cookware.drain_insert import insert
from assets.cookware.pot import INTERIOR, POT_FLOOR, RIM, pot
from assets.cookware.salad_bowl import FLOOR, bowl
from assets.cookware.skillet import skillet
from assets.ingredients.fresh_cabbage import bundle
from assets.ingredients.potato import BOILER, potato
from assets.utensils.spoons import wooden_spoon
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import cyl, group, lathe
from core.timing import FRAMES
from effects.boil import foam, rolling_boil
from effects.liquids import horizontal_cut, liquid, set_level
from effects.steam import steam
from operations.boil import water_surface
from operations.buttered_cabbage import _position, tip_greens
from operations.cover import jug_pour
from operations.crostini import frame_camera
from operations.mash import CENTERS, mash, pressed_potato
from operations.mustard_cream import nutmeg
from operations.pan_drippings import first_spill, juice_head
from operations.pour import flow, tip_angles
from operations.rinse_potatoes import wash_potatoes
from operations.seasoning import shake

MILK = '#fff7dd'
MILK_DEPTH = 200/(pi*8.94**2)


def rinse_roots(view):
    wash_potatoes(view)
    tray = insert(None)
    cam = bpy.context.scene.camera
    for f in FRAMES:
        # Follow the bed of six as each tuber is lifted and turned in the spray.
        dx = sum(ease(f, t, t+10) for t in (12, 26)) - sum(ease(f, t, t+10) for t in (54, 68))
        x = 7*(1-dx-ease(f, 88, 105))
        y = 2.985-5.25*ease(f, 43, 53)+2.62*ease(f, 88, 105)
        key(tray, f, (x, y, -3.4-BOILER.radius))
        frame_camera(cam, f, (.61*x-1, .6*y, 1.42), 41, 31 if view == 'main' else 47, 6)


def salted_boil(view):
    pan = pot(0)
    hob(pan, Heat.TO_HIGH)
    wire = basket()
    wire.location.z = .96
    crowns = []
    for x in (-4.86, 0, 4.86):
        for y in (-3.33, 3.33):
            tuber = potato((x, y, 0), parent=wire)
            crowns.append((x, y, 1.62))
            tuber['body'] = tuber.name
            tuber['inside'] = pan['wall']
    water_surface(pan, lambda f: 5.88, start=54, stop=106)
    shake(pan, crowns, pepper=False, first=17, duration=18, level=5.88)
    shaker = next(obj for obj in pan.children if obj.name == 'Salt shaker')
    key(shaker, 57, (19, 5.7, 13.32))
    key(shaker, 69, (36, 5.7, 14))
    cam = camera((5.5, 0, 6), 41, 54 if view == 'main' else 68, 3)
    origin = cam.location.copy()
    for f in range(56, 106):
        t = ease(f, 56, 92)
        key(cam, f, (origin.x-5.5*t, origin.y, origin.z-2*t))
        cam.data.ortho_scale = 41-10*t
        cam.data.keyframe_insert('ortho_scale', frame=f)


def boil_milk(view):
    pan = pot(0)
    hob(pan, Heat.TO_MEDIUM)
    milk = liquid(lathe('Hot milk', [(0, 0), (8.58, 0), (8.86, .16), (8.96, .46),
                                    (8.96, 1), (0, 1)], finish('Milk', MILK, .28),
                        (0, 0, POT_FLOOR), pan))

    def level(f):
        return POT_FLOOR+MILK_DEPTH*ease(f, 15, 44)

    jug = jug_pour((2.3, .61, 17.04), level, start=10, end=39, contact=54.55, offset=5.5,
                   color=MILK, width=.89)
    jug.parent = group('Clear the empty jug')
    key(jug.parent, 45, (0, 0, 0))
    key(jug.parent, 61, (34, 0, 3))
    surface = group('Milk surface', (0, 0, level(105)), pan)
    rolling_boil(surface, 63, 106, color='#f7e9bc')
    for i, x in enumerate((-4.33, .77, 5.3)):
        airy = foam(surface)
        airy.location = (x, 2.45*sin(i*2), .04)
        vapor = steam(surface, x, 3.11, 0, 10.1, x)
        for f in (54, 70, 87, 105):
            w = ease(f, 64+i*6, 97+i*3)
            scale_at(airy, f, (1.45*w, 1.24*w, .91*w))
            scale_at(vapor, f, (w,)*3)
    cam = camera((0, 0, 0), 42)
    for f in FRAMES:
        t = ease(f, 48, 84)
        amount = ease(f, 15, 44)
        scale_at(milk, f, (amount**.25, amount**.25, MILK_DEPTH*amount**.5))
        frame_camera(cam, f, (5-1.6*t, 0, 8.16-4.2*t), 45-4*t,
                     54 if view == 'main' else 68, 3)


def pour_milk(view):
    shell = bowl()
    for x, y in CENTERS:
        potato((x, y, FLOOR), parent=shell.parent)
    hot = pot(0)
    # Rotate the saucepan so both ear handles stay clear of the stream.
    pivot = group('Hot saucepan')
    hot.parent = pivot
    hot.rotation_euler.z = pi/2
    profile = [(r, h-RIM) for r, h in INTERIOR]
    plane = horizontal_cut('Hot milk', [(0, POT_FLOOR), *INTERIOR, (0, RIM)], MILK, hot)
    contact = first_spill(profile, 200)
    angles = tip_angles(profile, 21, 76, contact)
    lip = (3.1, -3.32, 14.22)
    for f in FRAMES:
        approach, retreat = ease(f, 1, 21), ease(f, 78, 105)
        a = angles.get(f, contact*approach if f < 21 else pi/2*(1-retreat))
        x, y, z = lip
        x += 6*(1-approach)+33*retreat
        key(pivot, f, (x+9*cos(a)+RIM*sin(a), y, z+9*sin(a)-RIM*cos(a)), (0, -a, 0))
        head = juice_head(profile, a, 200, RIM) if f < 21 else 0
        set_level(plane, f, z-head if f < 76 else -2)
    flow('Milk stream', MILK, lip, -3.1, lambda _: FLOOR+4.78, .87, angles, 5,
         highlight='#fffdf8', ripples=False)
    pool = liquid(cyl('Milk bath', (0, 0, FLOOR), 9.84, 1, MILK, .12, shell.parent))
    for f in range(26, 82):
        t = ease(f, 26, 81)
        scale_at(pool, f, (t**.35, t**.35, .91*t**.3))
        key(pool, f, (0, 0, FLOOR+.455*t**.3))
    for x in (-5.2, 0, 5.2):
        steam(shell.parent, x, 3.34, 5, 6.8, x)
    vapor = steam(None, *lip, 7, .36)
    for f in FRAMES:
        scale_at(vapor, f, (ease(f, 10, 23)*(1-ease(f, 68, 77)),)*3)
    camera((7, 0, 11.39), 52, 48 if view == 'main' else 59, 5)


def mash_bowl():
    shell = bowl()
    body = shell.parent
    body['wall'] = shell.name
    spuds = []
    for x, y in CENTERS:
        potato_root = pressed_potato(x, y).parent
        potato_root.parent = body
        spuds.append(potato_root)
    return body, spuds


def greens_on_mash():
    pieces = []
    for i in range(24):
        part = bundle(i, cooked=True)
        part.location, part.rotation_euler.z = _position(i)
        pieces.append(part)
    pieces.sort(key=lambda p: p.location.x)
    return pieces


def _spot(i, t):
    x, y = CENTERS[i//4]
    a = i*pi/2
    return (x+1.29*cos(a+3.1*t), y+1.57*sin(a+3.1*t), FLOOR+1.34+.31*(1-t)), a+2*t


def fold(view):
    body, spuds = mash_bowl()
    pan = skillet()
    portions = greens_on_mash()
    order = sorted(range(24), key=lambda i: _spot(i, 0)[0][0])
    tip_greens(pan, 17.22, 4.37, portions, [_spot(i, 0) for i in order], start=12, end=28,
               lip=(4, 0, 11.83), source=(31, 0, 8.44), handle=-pi/2)
    spoon = wooden_spoon()
    for f in range(31, 73):
        reach = 1-ease(f, 31, 43)+ease(f, 63, 72)
        t = ease(f, 42, 64)
        a = 6.28*t
        key(spoon, f, (-5.65*cos(a)-45*reach**2, 4.38*sin(a),
                       4.12+16*reach+.39*sin(2*a)), (.06, .12, 2.7+.24*sin(a)))
        for p, i in zip(portions, order, strict=True):
            pos, angle = _spot(i, t)
            if f >= 38:
                key(p, f, pos, (0, 0, angle))
        for k, spud in enumerate(spuds):
            x, y = CENTERS[k]
            weight = sin(pi*t)
            key(spud, f, (x+.52*weight*sin(k+a), y+.43*weight*cos(k+a), FLOOR),
                (0, 0, .28*weight*sin(a-k)))
    graph = bpy.context.evaluated_depsgraph_get()
    bpy.context.scene.frame_set(72)

    def height(x, y):
        _, loc, *_ = bpy.context.scene.ray_cast(graph, (x, y, 5.63), (0, 0, -1))
        return loc.z+.18

    shake(body, [], pepper=False, first=70, duration=7, level=3.12, surface=height)
    salt = next(o for o in body.children if o.name == 'Salt shaker')
    salt.parent = group('Bring over the salt', parent=body)
    for f, y in ((48, 48), (57, 0), (78, 0), (87, 47)):
        key(salt.parent, f, (0, y, 0))
    nutmeg(body, 90, height)
    cam = camera((0, 0, 0), 84)
    for f in FRAMES:
        close = ease(f, 34, 61)
        frame_camera(cam, f, (19-15*close, 0, 13-6.1*close), 95-51*close,
                     43 if view == 'main' else 60, 2)


def absorb_and_mash(view):
    mash(view)
    bath = liquid(cyl('Milk bath', (0, 0, FLOOR), 9.84, 1, MILK, .12))
    for f in range(1, 76):
        depth = .91*(1-ease(f, 7, 75))
        scale_at(bath, f, (1, 1, depth))
        key(bath, f, (0, 0, FLOOR+depth/2))
