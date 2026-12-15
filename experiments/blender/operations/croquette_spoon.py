"""Lift a heaped tablespoon of meat and spread it with the convex side of the bowl."""

from math import cos, pi, sin, tau

import numpy as np
from mathutils import Matrix, Vector

from assets.cookware import salad_bowl
from assets.cookware.board import board
from assets.ingredients import cooked_filling
from assets.ingredients.crepe import THICKNESS, crepe
from assets.ingredients.croquette_filling import MEAT, filling
from assets.utensils.tablespoon import ASPECT, INTERIOR, tablespoon
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, hidden_at, key
from core.timing import FRAMES
from operations.fritter_portion import OFFSET, TILT
from operations.pastry import shape_poses

BOWL = (-33, 0, -2.16)
HEAP = 2.92


def _scoop_mark():
    dish = salad_bowl.bowl().parent
    dish.location = BOWL
    root, meat, flecks = cooked_filling.filling(salad_bowl.FLOOR)
    root.parent = dish
    grid = cooked_filling.contour(salad_bowl.FLOOR)
    x, y, z = grid.transpose(2, 0, 1)
    track = np.exp(-((x+.46)/3.45)**2-(y/2.08)**2)
    z -= (z-salad_bowl.FLOOR)*(.035+.54*track)
    shape_poses(meat, [9, 19], lambda _: grid, 'Scoop')
    for fleck, u, v in flecks:
        key(fleck, 9, fleck.location)
        key(fleck, 19, grid[u, v])
    return meat.active_material


def _spoonful(coords):
    # The spoon turns over before release. Its contents land dome first.
    x, y, z = coords.T
    x, y = x*.52, y*.39
    radius = np.hypot(x/ASPECT, y)
    depth = -np.interp(radius, *np.asarray(INTERIOR).T)
    heap = HEAP*np.sqrt(np.maximum(0, 1-(radius/1.83)**2))
    heap += .073*np.sin(7*x+y)*np.cos(8*y-2*x)+.062*np.sin(13*x-6*y)
    heap *= HEAP/np.max(heap)
    amount = np.clip(z/np.maximum(.17, 1.08-.32*radius**2), 0, 1)
    height = (depth-.06)*amount-heap*(1-amount)
    return np.column_stack((x, y, height))


def _transfer(tool, body):
    hidden_at(body, 10.5, True)
    hidden_at(body, 11, False)
    for n in range(2, 81):
        f = n/2
        dip = ease(f, 1, 11)-ease(f, 15, 23)
        draw = ease(f, 6, 16)
        travel = ease(f, 21, 38)
        turn = ease(f, 32, 40)
        x = BOWL[0]+2.85-4.9*draw+(2.05-BOWL[0])*travel
        pos = (x, MEAT.centre*travel, 9.5-7.83*dip-4.78*turn)
        tilt = -.49*(1-ease(f, 14, 23))
        key(tool, f, pos, (pi*turn, tilt, 0))
        if f >= 11:
            key(body, f, pos, (pi*(turn-1), tilt, 0))
    for f in range(41, 45):
        fall = ((f-40)/4)**2
        key(body, f, (0, MEAT.centre, 4.72-(4.72-THICKNESS-HEAP)*fall))
    key(tool, 44, (0, MEAT.centre, 7.18), (pi, 0, 0))
    key(tool, 50, (OFFSET, MEAT.centre, 6.32), (0, -TILT, 0))


def _spread(tool, body, coords):
    local = coords-(0, MEAT.centre, THICKNESS)
    cup = _spoonful(local)
    mound = local*(.66, .64, 2.34)
    x, y, z = mound.T
    # Keep a record of the patches reached by the spoon. The rim of the
    # crêpe stays bare, and the last stroke leaves the exact fold pose.
    pressed = np.zeros_like(z)
    bowl = next(part for part in tool.children if part.name == 'Spoon bowl')
    tilt = Matrix.Rotation(-TILT, 3, 'Y') @ bowl.matrix_basis.to_3x3()
    back = np.array([tilt @ v.co for v in bowl.data.vertices])
    bowl_faces = [face.vertices[:] for face in bowl.data.loop_triangles]
    faces = [face.vertices[:] for face in body.data.loop_triangles]

    def pose(f):
        if f < 19:
            loading = cup.copy()
            loading[:, 2] *= .05+.95*ease(f, 11, 18)
            return loading
        if f <= 44:
            return cup
        if f < 53:
            return cup+(mound-(0, 0, HEAP)-cup)*ease(f, 44, 49)
        t = ease(f, 53, 96)
        a = tau*1.72*t
        u, v = 3.25*t**.55*cos(a), 2.6*t**.55*sin(a)
        d = ((x-u)/2.64)**2+((y-v)/1.94)**2
        pressure = np.exp(-d*.79)
        np.maximum(pressed, pressure, out=pressed)
        amount = ease(f, 53, 61)*pressed
        amount += (1-amount)*ease(f, 69, 96)
        surface = mound+(local-mound)*amount[:, None]
        surface[:, 2] *= 1-.17*pressure*sin(pi*t)
        # Lower the actual convex bowl onto the flecks, not a nominal mound height.
        spoon = Surface(back+(u+OFFSET, v, 0), bowl_faces)
        height = spoon.drop(0, [Surface(surface, faces)])
        key(tool, f, (u+OFFSET, MEAT.centre+v, THICKNESS+height+.012), (0, -TILT, 0))
        return surface-(0, 0, HEAP)

    strokes = [n/2 for n in range(106, 193)]
    shape_poses(body, [1, 11, 18, 44, 49, *strokes], pose, 'Spread')
    key(tool, 105, (23, 4.1, 7.11), (0, -.38, .4))


def spread_meat(view):
    board()
    crepe(radius=MEAT.radius)
    mince = _scoop_mark()
    tool = tablespoon()
    body, coords = filling(MEAT)
    # The underside of the portion faces up until the spoon turns over.
    body.data.materials.append(mince)
    for face in body.data.polygons:
        if face.center.z < THICKNESS+.001:
            face.material_index = len(body.data.materials)-1
    _transfer(tool, body)
    _spread(tool, body, coords)
    width = 36 if view == 'main' else 42
    cam = camera((0, -.41, 1.45), width, 48 if view == 'main' else 64, 10)
    home = cam.location.copy()
    for f in FRAMES:
        follow = ease(f, 17, 41)
        open_view = 1-ease(f, 38, 58)
        close = ease(f, 95, 105)
        key(cam, f, home+Vector((-26.4*(1-follow)+2.05*(1-close), 0, 3.7*open_view)))
        cam.data.ortho_scale = width+3*(1-close)+13*open_view+16*4*follow*(1-follow)
        cam.data.keyframe_insert('ortho_scale', frame=f)
