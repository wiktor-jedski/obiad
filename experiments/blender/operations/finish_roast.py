"""Fold broken feta through the roast and pour the hot mixture into a serving bowl."""

from math import pi, sin

import bpy
from mathutils import Euler, Matrix, Vector

from assets.cookware.roaster import SEAT
from assets.cookware.salad_bowl import bowl
from assets.utensils.spoons import wooden_spoon
from core.camera import camera
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from effects.rigid_food import bake_contacts
from effects.steam import steam
from operations.baked_feta import filled_dish
from operations.crostini import frame_camera
from operations.fork_folding import opened_curd

SERVE_Y = -26.6


def _spoon(f):
    # Enter at an edge, scoop toward the centre and lift clear on each return.
    a, b, c = (ease(f, t, t+17) for t in (10, 40, 70))
    right, left = ease(f, 24, 35), ease(f, 54, 65)
    enter, leave = 1-ease(f, 1, 13), ease(f, 88, 102)
    x = 7.63-10.82*a-4.1*right+11.47*b+3.09*left-12.72*c+7*(enter-leave)
    y = -.83-2.36*sin(pi*a)+1.82*right+2.01*sin(pi*b)+1.6*left-3.98*c+8*(enter+leave)
    lift = sum(ease(f, t, t+10)-ease(f, t+12, t+25) for t in (18, 48, 78))
    z = 6.05+6.46*lift+16*(enter+leave)
    position = Vector((x, y, z))
    position.y += .77*(ease(f, 30, 36)-ease(f, 42, 48))
    position.z += .64+.85*ease(f, 28, 34)+.03*ease(f, 55, 61)+4*(1-ease(f, 1, 7))
    roll = .41-.88*a+.99*b-1.08*c
    rot = Euler((roll, -.06+.39*lift, 1.16+.63*right-.68*left-.66*lift))
    return Matrix.LocRotScale(position, rot, None)


def _tip(f):
    # Pour over the long side between the handles, not across a lug.
    lift = ease(f, 1, 19)
    reach = ease(f, 14, 40)
    tilt = 1.38*ease(f, 16, 43)+.67*ease(f, 40, 73)
    away = ease(f, 76, 105)
    rot = Euler((tilt-1.42*away, 0, 0))
    edge = Vector((0, -8.61, SEAT))
    lip = edge.lerp(Vector((0, SERVE_Y+4.4, SEAT)), reach)
    lip.z += 11*lift-8.34*ease(f, 32, 48)+8*away
    lip.y += 52*away
    return Matrix.LocRotScale(lip-rot.to_matrix() @ edge, rot, None)


def _animate(tool, motion):
    for f in FRAMES:
        m = motion(f)
        key(tool, f, m.translation, m.to_euler('XYZ', tool.rotation_euler))


def _roast(*, serving):
    dish, _, cheese, _, aromatics = filled_dish(baked=True)
    pan = next(o for o in dish.children if o.name == 'Enamel dish')
    cubes = [o for o in dish.children if o.name.startswith('Skin-on pumpkin')]
    for (i, j), piece in cheese.items():
        piece.location = opened_curd(i, j)
        piece.rotation_euler.z = .081*sin(i+4*j)
    food = [*cubes, *aromatics, *cheese.values()]
    for piece in food:
        piece.parent = None
    spoon = wooden_spoon()
    bake_contacts(food, [(pan, None)], release=7, tool=(spoon, _spoon), final_only=serving)
    if serving:
        bpy.data.batch_remove(ids=[*spoon.children, spoon])
    else:
        _animate(spoon, _spoon)
    return dish, pan, food


def fold_feta(view):
    _roast(serving=False)
    camera((0, 0, 7.12), 43, 45 if view == 'main' else 58, 6)


def serve_hot(view):
    dish, pan, food = _roast(serving=True)
    wall = bowl()
    wall.parent.location.y = SERVE_Y
    wall.parent.scale = (1.24,)*3
    handles = [(o, _tip) for o in dish.children if o.name.startswith('Lug')]
    bake_contacts(food, [(pan, _tip), *handles, (wall, None)], release=1)
    _animate(dish, _tip)
    for plume in dish.children:
        if plume.name.startswith('Rising steam'):
            scale_at(plume, 1, (1,)*3)
            scale_at(plume, 16, (0,)*3)
    for i in (-1, 0, 1):
        plume = steam(wall.parent, 4.23*i, 1.91, 4.08, 5.64, 2*i)
        scale_at(plume, 55, (0,)*3)
        scale_at(plume, 75, (1,)*3)
    cam = camera((0, 0, 0), 67)
    for f in FRAMES:
        follow, close = ease(f, 10, 52), ease(f, 77, 105)
        high = view != 'main'
        reach = ease(f, 18, 33)-ease(f, 33, 47)
        height = 6.4+5.23*ease(f, 1, 19)+3.27*follow-9.58*close+2.42*reach
        focus = (0, -14.2+(SERVE_Y+14.2)*follow, height)
        width = 70+9*high+10*reach-(21+4*high)*close
        frame_camera(cam, f, focus, width, (48 if high else 31)+17*close, 61-42*close)
