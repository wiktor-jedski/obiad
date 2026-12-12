"""Slide loose ingredients off a board or scoop and into a pan."""

from math import cos, pi, radians, sin
from random import Random

from mathutils import Vector

from assets.utensils.transfer import grain_scoop, transfer_board
from core.motion import ease, key


def tip_board(pan, first, last):
    board = transfer_board(pan)
    poses = {}
    for f in range(1, last+23):
        reach, leave = ease(f, 1, first), ease(f, last+2, last+22)
        tilt = radians(23*reach+9*ease(f, first, last)-28*leave)
        lip = Vector((3.45+7.13*(1-reach)+26*leave, 0, 11.72+.75*(1-reach+leave)))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _on_slope(lip, tilt, x, y, z):
    return lip + Vector((x*cos(tilt)-z*sin(tilt), y, x*sin(tilt)+z*cos(tilt)))


def slide(piece, poses, start, x, y, dz, angle, end, landing_angle, clearance=.81):
    """Follow the board until the trailing edge clears, then fall into the pot."""
    travel = (x+clearance)/.47
    for f in range(1, start+1):
        lip, tilt = poses[f]
        u = max(0, 1-(start-f)/travel)
        along = x-(x+clearance)*u
        release = _on_slope(lip, tilt, along, y, dz)
        key(piece, f, release, (0, -tilt, angle))
    for dt in range(1, 11):
        t = dt/10
        pos = release.lerp(Vector(end), t)
        # The first part of the flight continues down the slope, even for
        # pieces that tumble back to the near side of the pan.
        pos.x -= max(0, end[0]-release.x+3)*t*(1-t)
        pos.z = release.z+(end[2]-release.z)*t*t
        key(piece, start+dt, pos, (.23*sin(pi*t), -tilt*(1-t), angle+(landing_angle-angle)*t))


def pour_grains(pan, kernels):
    lanes, columns = 7, 11
    if len(kernels) > lanes*columns:
        raise ValueError(f'The scoop holds at most {lanes*columns} kernels per pass')
    scoop = grain_scoop(pan)
    poses = {}
    for f in range(1, 50):
        reach = ease(f, 1, 12)
        leave = ease(f, 34, 49)
        angle = radians(24*reach + 13*ease(f, 12, 34)-32*leave)
        lip = Vector((3.21+6.6*(1-reach)+26*leave, -11*leave, 13.48))
        key(scoop, f, lip, (0, -angle, 0))
        poses[f] = lip, angle
    # Assign flights monotonically across the opening to avoid crossing streams.
    kernels.sort(key=lambda o: o.location.y)
    rng = Random(880)
    for lane in range(lanes):
        row = kernels[lane*columns:(lane+1)*columns]
        row.sort(key=lambda o: o.location.x)
        for col, kernel in enumerate(row):
            release = 12+col*2+lane%2
            end = kernel.location.copy()
            x = .68+.79*col+rng.uniform(-.06, .06)+.15*(lane%2)
            y = .836*(lane-3)+rng.uniform(-.1, .1)
            for f in range(1, release+1):
                lip, angle = poses[f]
                along = min(x, .41*(release-f)-.37)
                start = _on_slope(lip, angle, along, y, .11)
                key(kernel, f, start, (0, -angle, 0))
            for dt in range(1, 11):
                t = dt/10
                pos = start.lerp(end, t)
                pos.x -= max(0, end.x-start.x+3.45)*t*(1-t)
                pos.z = start.z + (end.z-start.z)*(.25*t+.75*t*t)
                key(kernel, release+dt, pos, (0, -angle*(1-t), 0))
