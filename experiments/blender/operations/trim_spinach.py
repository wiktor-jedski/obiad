"""Separate the long petioles and rinse the cupped blades in a wire sieve."""

from math import cos, hypot, pi, sin, tau

from assets.cookware.board import board
from assets.cookware.strainer import wire_height
from assets.ingredients.baby_spinach import leaf
from assets.ingredients.spinach_stalk import untrimmed_leaf
from core.camera import camera
from core.motion import ease, key
from operations.rinse import rinse


def pull_stems(view):
    board()
    for i, y in enumerate((5.15, 0, -5.15)):
        blade, stalk = untrimmed_leaf(i)
        yaw = pi/2+.065*cos(4*i)
        x = -2+.32*sin(4*i)
        snap = 14+i*31
        # Pull along the board. The blade follows the stem slightly until
        # the junction snaps; recoil separates the two groups of cut ends.
        for f in range(snap-9, snap+21):
            load = .58*ease(f, snap-9, snap)
            pull = ease(f, snap, snap+18)
            spring = ease(f, snap, snap+9)
            key(blade, f, (x+load-3.1*spring, y, 0), (0, 0, yaw-.071*spring))
            key(stalk, f, (x+load+3.46*pull, y-.5*pull, 0), (0, 0, yaw+.14*pull))
    camera((.55, 0, .1), 27.1, 53 if view == 'main' else 72)


def _drape(basket):
    # Spread the centre of each leaf over the mesh, curling the ends up
    # the steeper wall. Apply the same bend to the veins and midrib.
    for i in range(18):
        layer, lane = divmod(i, 3)
        a = lane*tau/3 + 1.15*layer
        r = 0 if i == 17 else 1.74+.28*layer
        blade = leaf(basket, (r*cos(a), r*sin(a), .063+.57*layer+.13*lane), i)
        blade.rotation_euler.z = a
        for obj in blade.children:
            if obj.type == 'MESH':
                points = obj.data.vertices
            else:
                points = obj.data.splines[0].points
            for pt in points:
                height = wire_height(hypot(r+pt.co.x, pt.co.y))
                pt.co.z += max(0, height-.45*layer)


def rinse_blades(view):
    rinse(view, fill=_drape, surface=3.54)
