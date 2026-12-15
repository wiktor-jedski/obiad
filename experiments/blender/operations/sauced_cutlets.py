"""Spread onion crescents and thick cream over the six portions, then bake uncovered."""

from math import cos, pi, sin

import bpy
from mathutils import Vector

from assets.cookware.batter_bowl import FILL, INTERIOR, RIM, batter_bowl
from assets.cookware.family_dish import FLOOR, family_dish
from assets.cookware.vessel import vessel
from assets.ingredients.cutlet import THIN, cutlet
from assets.ingredients.onion_strip import onion_strip
from core.camera import camera
from core.materials import finish, mat, tint
from core.motion import ease, key, scale_at
from core.primitives import lathe
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from operations.bake_dish import bake, heat_curls
from operations.crostini import frame_camera
from operations.cutlet_prep import CENTRES
from operations.mustard_cream import CREAM, VOLUME
from operations.pan_drippings import first_spill, juice_head
from operations.pour import flow, tip_angles
from operations.slide import slide
from operations.stir_fry import feed_board

BAKED = '#e9b55b'
ORDER = (0, 3, 4, 1, 2, 5)


def _cream_cap(root, i, color):
    # The thick cream spreads outward from the onion crowns and drapes down
    # the edge of the cutlet. Leave the tips of the upper crescents exposed.
    layer = liquid(lathe('Mustard glaze', [(0, 0), (3.4, 0), (3.82, .02), (4.11, .13),
                         (4.15, .29), (3.69, .53), (2.12, .68), (0, .74)], color,
                         (0, 0, THIN-.06), root, n=64))
    for v in layer.data.vertices:
        x, y, z = v.co
        d = 1+.08*sin(2*y+i)+.06*cos(x*2.7-y+i)
        v.co = x*d, y*d, z*(1+.092*cos(x+i)+.06*sin(y*3+i))
    return layer


def tray(*, spreading=False, pouring=False, baking=False, cooked=False):
    dish = family_dish()
    if spreading:
        poses = feed_board(dish, 19, 79, travel=23.08, height=11.36)
    meat = []
    shade = tint(CREAM, [(36, CREAM), (66, BAKED)]) if baking else finish(
        'Honey mustard', BAKED if cooked else CREAM, .28)
    for i, (x, y) in enumerate(CENTRES):
        root = cutlet(i, dish, baking=baking, cooked=cooked)
        root.location = (x, y, FLOOR)
        meat.append(root)
        for j in range(6):
            idx = 6*i+j
            piece = onion_strip(idx, strips=False, cooking=(42, 69) if baking else None)
            if not baking and not cooked:
                piece.data.materials[0] = mat('#fff8d7')
                piece.data.materials[1] = mat('#d7c68b')
            piece['role'] = 'soft'
            dx, dy = .72*sin(idx), 1.77*(j%3-1)
            dz = THIN+.19+.33*(j//3)
            yaw = .24*sin(idx*2.17)+pi*(j//3)
            if spreading:
                piece.parent = dish
                row = (i%3)*3+j%3
                release = 19+round(row*7.5)+j//3
                slide(piece, poses, release, .82+row*1.6, 2.64*(1-2*(i//3)),
                      .24+.34*(j//3), pi/2, (x+dx, y+dy, FLOOR+dz), yaw, clearance=1.27)
            else:
                piece.parent = root
                piece.location = (dx, dy, dz)
                piece.rotation_euler.z = yaw
        if not spreading:
            layer = _cream_cap(root, i, shade)
            if pouring:
                contact = 19+12*ORDER.index(i)
                for f in range(contact, contact+18):
                    amount = ease(f, contact, contact+17)
                    scale_at(layer, f, (amount**.55, amount**.55, amount**.25))
    if not spreading:
        pool = liquid(vessel('Pan sauce', [(17.38, 11.38, 1.89, 0), (17.65, 11.65, 2.16, 1)], shade, dish))
        pool.location.z = FLOOR+.005
        for f in FRAMES if pouring else (1,):
            t = ease(f, 26, 94) if pouring else 1
            scale_at(pool, f, (t**.5, t**.5, .76*t**.4))
            key(pool, f, (-11*(1-t**.5), 5*(1-t**.5), FLOOR+.005))
    return dish, meat


def onions(view):
    tray(spreading=True)
    cam = camera((0, 0, 0), 62)
    for f in FRAMES:
        wide = ease(f, 40, 76)-ease(f, 82, 105)
        frame_camera(cam, f, (5*wide, 0, 6), 53+12*wide, 49 if view == 'main' else 64, 4)


def sauce(view):
    tray(pouring=True)
    bowl = batter_bowl()
    profile = [(r, h-RIM) for r, h in INTERIOR]
    plane = horizontal_cut('Seasoned cream', FILL, CREAM, bowl)
    contact = first_spill(profile, VOLUME)
    angles = tip_angles(profile, 14, 84, contact)

    def lip(f):
        xy = Vector(CENTRES[ORDER[0]])
        for j in range(1, len(ORDER)):
            xy = xy.lerp(Vector(CENTRES[ORDER[j]]), ease(f, 23+12*(j-1), 27+12*(j-1)))
        return xy.x+3.1+1.01*sin(f*.52), xy.y+1.41*cos(f*.52), 13.61

    for f in FRAMES:
        enter = ease(f, 1, 14)
        leave = ease(f, 86, 101)
        theta = angles.get(f, contact*enter if f < 14 else pi/2*(1-leave))
        x, y, z = lip(f)
        r = INTERIOR[-1][0]
        key(bowl, f, (x+r*cos(theta)+RIM*sin(theta)+26*leave, y,
                      z+r*sin(theta)-RIM*cos(theta)), (0, -theta, 0))
        head = juice_head(profile, theta, VOLUME, RIM) if f < 14 else 0
        set_level(plane, f, z-head if f < 84 else -2)

    graph = bpy.context.evaluated_depsgraph_get()
    hits = {}
    for f in range(14, 89):
        x, y, _ = lip(f-5)
        _, point, *_ = bpy.context.scene.ray_cast(graph, (x-3.1, y, 4.7), (0, 0, -1))
        hits[f] = max(point.z, FLOOR+.76*ease(f, 26, 94))
    flow('Mustard stream', CREAM, lip, -3.1, hits.__getitem__, 1.08, angles, 5,
         highlight='#fff4c9', ripples=False)
    cam = camera((0, 0, 0), 62)
    for f in FRAMES:
        wide = ease(f, 30, 66)-ease(f, 84, 105)
        frame_camera(cam, f, (7*wide, 0, 9.5-6*ease(f, 85, 105)), 56+13*wide,
                     45 if view == 'main' else 61, 2)


def roast(view):
    dish, _ = tray(baking=True)
    heat_curls(dish, FLOOR+THIN+.66, start=72)
    bake(view, dish, size=55)
