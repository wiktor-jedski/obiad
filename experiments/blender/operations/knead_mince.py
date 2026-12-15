"""Press the filling against the curve of a bowl, gathering it between strokes."""

from math import cos, sin
from random import Random

import numpy as np

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.beef_patty import minced_meat
from assets.ingredients.minced_scallion import ring
from assets.ingredients.pasta_dough import loaf, mass
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.motion import ease, key
from core.primitives import ball
from operations.pastry import shape_poses


def _stroke(f):
    n = min(2, int((f-1)/34))
    t = f-34*n
    press = ease(t, 6, 21)-ease(t, 23, 35)
    reach = ease(t, 1, 6)-ease(t, 23, 31)
    x = (0, -2.35, 2.35)[n]*(ease(t, 1, 6)-ease(t, 25, 34))
    y = -6.73+11.68*press
    z = FLOOR+.14+2.17*(1-reach)
    return press, x, y, z


def _mash(f, wall):
    strength, x0, y0, _ = _stroke(f)
    mixed = ease(f, 9, 94)
    food = loaf(radii=(6.12+.31*strength-.76*mixed, 5.12-2.17*strength-.44*mixed),
                height=3.35+1.23*strength+.81*mixed, roughness=.89-.64*mixed)
    x, y, z = food.transpose(2, 0, 1)
    z += FLOOR+.008
    y += 7.79*strength+.16*x*sin(.095*f)*strength
    # The front of the mixture gathers against the paddle; the opposite side
    # bears on the measured profile of the stoneware, not its bounding box.
    y[:] = np.maximum(y, y0+.33-.61*np.maximum(0, abs(x-x0)-2.01)**2)
    radius = np.interp(z, wall[:, 1], wall[:, 0])-.026
    y[:] = np.minimum(y, np.sqrt(radius**2-x**2))
    return food


def _mix_ins(meat):
    rng = Random(2026)
    pieces = []
    for i in range(32):
        item, _ = ring(2+i%2, meat)
        item.rotation_euler = (.34*sin(i), .39*cos(i), i)
        pieces.append((item, rng.randrange(40, 61), rng.randrange(11, 23), .091))
    for i in range(18):
        sauce = i < 10
        label, shade = ('Soy sauce', '#512313') if sauce else ('Mustard', '#edaa24')
        item = ball(label, (0, 0, 0), (.97, .68, .18 if sauce else .46), shade, meat)
        pieces.append((item, 17+i if sauce else 21+i-10, (18 if sauce else 10)+i%3, .04))
    return pieces


def knead_pork(view):
    shell = bowl()
    wall = np.array(shell['cavity'])
    spatula = wooden_turner()
    material = minced_meat(('#ac4735', '#dd7a62', '#ea9681', '#ffd0aa'), cooked=((7, 0), (93, .26)))
    meat = mass('Ground pork', _mash(1, wall), material)
    meat['inside'] = shell.name
    pieces = _mix_ins(meat)

    def press(f):
        strength, x, y, z = _stroke(f)
        key(spatula, f, (x, y, z))
        grid = _mash(f, wall)
        for i, (item, u, v, offset) in enumerate(pieces):
            mix = ease(f, 7+i%15, 73+i%23)
            # Keep each piece on the deforming pork skin as the spoon folds
            # it under. Scallions remain as green flecks in the finished mince.
            a = grid[u, v]
            b = grid[17+(i*19)%42, 12+(i*7)%11]
            p = a+(b-a)*mix
            p[2] += offset-mix*(.21 if i < 32 else 1.04)-.18*strength
            key(item, f, p)
        return grid

    press(1)
    shape_poses(meat, range(1, 106), press, 'Work against wall')
    camera((0, .4, 6.05), 39.5, 47 if view == 'main' else 62, 21)
