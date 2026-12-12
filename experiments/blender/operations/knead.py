"""Stretch, fold and knead, then cut portions and keep the reserve covered."""

from math import pi, sin

import numpy as np

from assets.cookware.board import board
from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.pasta_dough import (
    PHASE,
    PITCH,
    loaf,
    mass,
    portion_grid,
    shaggy_dough,
)
from assets.utensils.pastry import bench_scraper
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.drape import cover_bowl
from operations.pastry import shape_poses


def _knead(frame):
    final = ease(frame, 88, 104)
    if frame <= 4:
        return shaggy_dough()
    second = frame >= 50
    t = frame-46 if second else frame
    push = ease(t, 4, 17)
    turn = ease(t, 16, 33)
    knead = ease(t, 32, 50)
    # Stretch out a low oval and work the lip back towards the cook. Map
    # distance along the slab into arc length, then continue on its tangent.
    spread = loaf(radii=(8.17, 10.37), height=3.24, roughness=.03 if second else .21)
    x, y, z = spread.transpose(2, 0, 1)
    y += .092*x*(1 if second else -1)
    z *= 1-.27*np.exp(-.19*(y-.52)**2)*(1-turn)
    radius = 1.87+.82*(1-turn)
    arc = np.maximum(0, y+.88)
    theta = np.minimum(pi*turn, arc/radius)
    tail = arc-radius*theta
    rho = radius+1.6-z
    y[:] = y-arc + rho*np.sin(theta)+tail*np.cos(theta)+3.36*turn
    z[:] = 1.6+radius - rho*np.cos(theta)+tail*np.sin(theta)
    z -= .24*tail*ease(t, 28, 36)
    if second:
        start = loaf(radii=(7.94, 5.96), height=6.01, roughness=.29)
    else:
        start = shaggy_dough()
    # The folded tip becomes the new crown as the layers compress, then the
    # skin relaxes. Moving the profile coordinates avoids unrolling the flap.
    phase = PHASE+.94*(1+np.cos(PHASE))*(1-ease(t, 41, 50))
    target = loaf(radii=(7.94, 5.96), height=6.01, roughness=0 if second else .29, phase=phase)
    result = (start*(1-push)+spread*push)*(1-knead)+target*knead
    result[:, :, 2] *= 1-.23*sin(pi*knead)
    result[:, :, 0] *= 1+.08*sin(pi*knead)
    result[:, :, 1] *= 1+.13*sin(pi*knead)
    if final:
        result = result*(1-final)+loaf()*final
    return result


def knead_dough(view):
    board()
    dough = mass('Kneaded dough', shaggy_dough())
    shape_poses(dough, range(4, 105), _knead, 'Stretch and fold')
    camera((0, 0, 3.42), 35.6 if view == 'main' else 39, 32 if view == 'main' else 55, 24)


BOWL_X = 33.6
CENTRE = 4.8
LANES = (CENTRE+PITCH, CENTRE, CENTRE-PITCH)
HITS = (12, 32, 52)


def _blade_height(f, hit):
    return .012+7.13*(1-ease(f, hit-8, hit)+ease(f, hit, hit+7))


def _portion(index):
    original = portion_grid(index)
    piece = mass('Dough portion', original)
    for cap in piece.data.polygons[:2]:
        cap.use_smooth = False
    home = CENTRE+(1.5-index)*PITCH
    hit = HITS[min(index, 2)]

    def pose(f):
        points = original.copy()
        x, y, z = points.transpose(2, 0, 1)
        # Only the pastry directly below a descending cutting edge yields;
        # open a kerf around the thin blade rather than passing through it.
        for side, lane in ((1, index-1), (-1, index)):
            if 0 <= lane < len(HITS):
                low = _blade_height(min(f, HITS[lane]), HITS[lane])
                contact = np.clip((z.max()-low+.2)/.14, 0, 1)
                pressure = np.clip((z-low+.67)/.66, 0, 1)
                x -= side*(.074*contact+.032*pressure)*np.clip((side*x-1.81)/.84, 0, 1)
        if index < 3:
            rest = ease(f, hit+11, hit+30)
            x *= 1+.061*rest
            y *= 1+.047*rest
            z *= 1-.12*rest
        return points

    shape_poses(piece, range(1, hit+32), pose, 'Part dough')
    for f in FRAMES:
        if index == 3:
            key(piece, f, (home-.96*ease(f, hit+5, hit+15), 0, 0))
        else:
            # Leave straight up. Cross both rims above their highest point,
            # centre over the open bowl, then drop to the measured floor.
            release = ease(f, hit, hit+9)
            up = ease(f, hit+5, hit+15)
            carry = ease(f, hit+11, hit+25)
            down = ease(f, hit+22, hit+32)
            x = home+.68*release+(BOWL_X+(1-index)*6.12-home-.68)*carry
            z = 6.96*up-(6.96+2.16-FLOOR)*down
            key(piece, f, (x, -2.54*sin(pi*carry), z))


def divide_dough(view):
    board()
    bowl().parent.location = BOWL_X, 0, -2.16
    cover_bowl(BOWL_X, 81, 105).location.z = -2.16
    for i in range(4):
        _portion(i)
    divider = bench_scraper()
    for f in FRAMES:
        x, z = LANES[0], 7.142
        for i, hit in enumerate(HITS):
            if i:
                x -= PITCH*ease(f, hit-13, hit-8)
            if hit-8 <= f <= hit+7:
                z = _blade_height(f, hit)
        leave = ease(f, 67, 80)
        key(divider, f, (x-7.63*ease(f, 59, 67), 0, z-6.15*leave), (0, -pi/2*leave, 0))
    cam = camera((-1, 0, 5.95), 39, 38 if view == 'main' else 53, 17)
    key(cam, 16, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=16)
    cam.location.x += 18.7
    cam.location.z -= 2.03
    key(cam, 37, cam.location)
    cam.data.ortho_scale = 72.5
    cam.data.keyframe_insert('ortho_scale', frame=37)
