"""Tip a loaded round vessel: horizontal stock and loose food share the same low lip."""

from math import cos, pi, sin, sqrt

from mathutils import Matrix, Vector

from core.motion import ease, key
from core.timing import FRAMES
from effects.liquids import horizontal_cut, set_level
from operations.pan_drippings import first_spill, juice_head
from operations.pour import tip_angles


def liquid_angles(source, profile, name, color, ml, lip, start, end):
    radius, height = profile[-1]
    local = [(r, z-height) for r, z in profile]
    contact = first_spill(local, ml)
    angles = tip_angles(local, start, end, contact)
    cut = horizontal_cut(name, [(0, profile[0][1]), *profile, (0, height)], color, source)
    for f in range(1, end+1):
        angle = angles.get(f, contact*ease(f, 2, start))
        head = juice_head(local, angle, ml, height-profile[0][1]+radius) if f < start else 0
        set_level(cut, f, lip(f)[2]-head if f < end else -2)
    return angles


def pivot(source, radius, height, lip, angle):
    """Keep the rim pivot in world space even as the heel swings past vertical."""
    poses = {}
    for f in FRAMES:
        a = angle(f)
        center = Vector(lip(f))+Vector((radius*cos(a)+height*sin(a), 0,
                                       radius*sin(a)-height*cos(a)))
        key(source, f, center, (0, -a, 0))
        poses[f] = center, a
    return poses


def slip(piece, poses, start, leave, target, yaw, *, radius, height, margin, flight=8, roll=0):
    """Slide along the base, round the shoulder, then fall from the low side.

    Source coordinates start in vessel space, targets in the receiving frame.
    The leading edge stays inside the wall until the piece turns over the rim.
    """
    start_pos = piece.location.copy()
    turn = piece.rotation_euler.z
    end = Vector(target)
    # A shallow receiving pan can be wider than the sieve: keep the
    # outgoing lane on the sieve's low arc, even for an outer destination.
    reach = .89*(radius-margin)
    lane = max(-reach, min(reach, .52*start_pos.y+.48*end.y))
    edge = -sqrt((radius-margin)**2-lane**2)
    piece.rotation_mode = 'ZYX'
    for f in range(1, leave+1):
        center, a = poses[f]
        if roll:
            # Loose beans accelerate across the inclined base, with the
            # same fixed travel time over the lip for every row.
            t = max(0, min(1, (f-start)/(leave-roll-start)))
            contact = t*(.62+.38*t)
            climb = ease(f, leave-roll, leave)
            u = .92+.08*climb
        else:
            u = ease(f, start, leave)
            contact = min(1., u/.78)
            climb = ease(u, .55, 1)
        local = start_pos.lerp(Vector((edge, lane, start_pos.z)), contact)
        local.z += (height+margin-start_pos.z)*climb
        local.x -= margin*ease(u, .92, 1)
        release = center+Matrix.Rotation(-a, 3, 'Y') @ local
        key(piece, f, release, (0, -a, turn))
    yaw = turn+(yaw-turn+pi)%(2*pi)-pi
    for dt in range(1, flight+1):
        t = dt/flight
        pos = release.lerp(end, t)
        pos.z = release.z+(end.z-release.z)*t*t
        key(piece, leave+dt, pos, (.25*sin(pi*t), -a*(1-t), turn+(yaw-turn)*t))
