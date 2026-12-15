"""Quarter the mince, press four thin rounds, then season both faces."""

from math import pi, sin

from mathutils import Euler, Vector

from assets.cookware.board import board
from assets.ingredients.beef_patty import (
    BLOCK,
    CENTRES,
    GRID,
    HALF,
    mince_profile,
    patty,
    pepper,
)
from assets.utensils.pastry import bench_scraper
from assets.utensils.shaker import shaker
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.timing import FRAMES
from operations.tong_carry import turn


def shape_patties(view):
    board()
    blade = bench_scraper()
    for f in FRAMES:
        drop = ease(f, 2, 14)-ease(f, 15, 25)+ease(f, 31, 43)-ease(f, 44, 54)
        leave = ease(f, 53, 69)
        angle = pi/2*ease(f, 22, 33)-1.21*leave
        z = .014+5*(1-drop)-5*ease(f, 69, 81)
        key(blade, f, (14.98*leave, .32*leave, z), (0, 0, angle))
    for i, (x, y) in enumerate(CENTRES):
        root, meat = patty(i, block=True)
        key(root, 1, (x*BLOCK/GRID, y*BLOCK/GRID, HALF))
        key(root, 44, root.location)
        key(root, 63, (x, y, HALF))
        meat.shape_key_add(name='Quarter')
        disk = meat.shape_key_add(name='Flatten')
        disk.data.foreach_set('co', mince_profile(i).astype('f').ravel())
        for f, amount in ((55+9*i, 0), (76+9*i, 1)):
            disk.value = amount
            disk.keyframe_insert(data_path='value', frame=f)
    camera((.85, .3, 3.64), 46 if view == 'main' else 49, 36 if view == 'main' else 56, 14)


def season_patties(view):
    board()
    jar, holes = shaker(pepper=True)
    locations = {}
    for f in FRAMES:
        # Cross the board in a U, lift clear of the turn, then retrace the path.
        t = min(f, 106-f)
        x = GRID-2*GRID*ease(t, 11, 22)
        y = GRID*(1-2*ease(t, 3, 12)+2*ease(t, 21, 30))
        lift = ease(t, 33, 46)
        pulse = sin(1.25*t)
        loc = Vector((x+.85-10.2*lift, y-.27-8*lift, 7.61+.28*pulse+.65*lift))
        angle = Euler((.14, -2.94+.08*pulse, 0))
        key(jar, f, loc, angle)
        locations[f] = loc, angle.to_matrix()
    for i, (x, y) in enumerate(CENTRES):
        root, _ = patty(i)
        for f in FRAMES:
            z, flip, _ = turn(f-39-i, 22, HALF, 5.98)
            key(root, f, (x, y, z), (pi*flip, 0, 0))
        for side in (1, -1):
            at = (3, 11, 29, 21)[i]
            for j, p in enumerate(pepper(root, i, side)):
                launch = (at if side == 1 else 98-at)+j%6-2
                loc, rotation = locations[launch]
                start = loc+rotation @ (holes[2+j%2]+Vector((0, 0, .39)))
                delta = start-Vector((x, y, HALF))
                local = Vector((delta.x, side*delta.y, side*delta.z))
                end = p.location.copy()
                hidden_at(p, launch-1, True)
                hidden_at(p, launch, False)
                for dt in range(6):
                    u = dt/5
                    point = local.lerp(end, u)
                    point.z = local.z+(end.z-local.z)*u*(.65+.35*u)
                    key(p, launch+dt, point)
    camera((0, 1.1, 6.7), 48 if view == 'main' else 53, 36 if view == 'main' else 53, 4)
