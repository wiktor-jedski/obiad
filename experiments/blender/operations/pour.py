"""Tip by remaining volume and form a stream with a moving head, tail and ripples."""

from bisect import bisect_left
from itertools import pairwise
from math import acos, cos, pi, sin, sqrt, tau

from core.materials import mat
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import arc, mesh, tube
from core.timing import FRAMES
from effects.liquids import liquid, set_level


def volume(profile, tilt, head):
    """Integrate horizontal chords of the tipped cup in its local coordinates."""
    radius = profile[-1][0]
    total = 0
    for (r0, z0), (r1, z1) in pairwise(profile):
        for i in range(20):
            t = (i+.5)/20
            z, r = z0+(z1-z0)*t, r0+(r1-r0)*t
            # Signed chord distance from centre, normalized to this disc's radius.
            q = (head + z*cos(tilt) + radius*sin(tilt)) / (r*max(1e-8, sin(tilt)))
            q = max(-1, min(1, q))
            total += r*r*(acos(q)-q*sqrt(1-q*q))*(z1-z0)/20
    return total


def tip_angles(profile, start, end, contact):
    # Invert the remaining volume so the action doesn't rush through its middle.
    samples = [contact + (pi/2-contact)*i/240 for i in range(241)]
    full = volume(profile, contact, 0)
    drained = [1-volume(profile, angle, 0)/full for angle in samples]
    result = {}
    for f in range(start, end+1):
        i = max(1, bisect_left(drained, ease(f, start, end)))
        u = (ease(f, start, end)-drained[i-1])/(drained[i]-drained[i-1])
        result[f] = samples[i-1] + u*(samples[i]-samples[i-1])
    return result


def flow(name, color, origin, distance, level, width, angles, flight, *, highlight='#ffd194',
         ripples=True, parent=None):
    """A tapered ballistic ribbon. Its advancing head and departing tail move with gravity."""
    # A moving spout only changes the path of liquid that has not yet left it.
    def lip(f):
        return origin(f) if callable(origin) else origin

    start, end = min(angles), max(angles)
    sign = 1 if distance > 0 else -1
    rings, n = 21, 14
    faces = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j)
             for i in range(rings) for j in range(n)]
    faces += [tuple(range(n)), tuple(range(rings*n, (rings+1)*n))]

    def points(frame):
        lo, hi = max(0, (frame-end)/flight), min(1, (frame-start)/flight)
        x, y, z = lip(frame)
        surface = level(frame)
        for i in range(rings+1):
            if i == 0 and frame < end:
                # The throat starts just *inside* the level surface. Narrow the
                # submerged portion as the rotated wall approaches horizontal.
                angle = angles[frame]
                gap = max(0, cos(angle)-(.043 if distance > 0 else 0)*sin(angle))
                for j in range(n):
                    a = tau*j/n
                    yield (x-sign*.54, y+.55*sqrt(gap)*sin(a), z+.14*(1+cos(a))-.065*gap)
                continue
            u = (i-1)/(rings-1)*hi if frame < end else lo+(hi-lo)*i/rings
            x, y, z = lip(frame-flight*u)
            drop = z-surface+.06
            t = (frame-start-flight*u)/(end-start)
            r = width*(.36 + .64*sqrt(max(0, 4*t*(1-t))))*(1+.07*sin(18*u-frame*.85))
            dx = abs(distance)*(1-(1-u)**2.7)
            # Turn a thin, vertical ribbon at the lip into a round, falling jet.
            rx = min(max(0, dx-.35), r*(.61-.15*u))
            ry = min(.55+dx, r)
            rz = .183*max(0, 1-u/.2)
            for j in range(n):
                a = tau*j/n
                yield (x + sign*(dx+rx*cos(a)), y + ry*sin(a),
                       z + .34*(1-u)**2 - drop*u*u + rz*cos(a))

    obj = liquid(mesh(name, list(points(start+1)), faces, color, parent=parent, smooth=True))
    obj.data.materials.append(mat(highlight))
    for polygon in obj.data.polygons:
        if polygon.index < rings*n and polygon.index % n == 9:
            polygon.material_index = 1
    obj.shape_key_add(name='Start')
    for f in range(start+2, end+flight):
        sk = obj.shape_key_add(name=f'Flow {f}')
        for v, co in zip(sk.data, points(f)):
            v.co = co
        for k, weight in ((f-1, 0), (f, 1), (f+1, 0)):
            sk.value = weight
            sk.keyframe_insert(data_path='value', frame=k)
    for f, visible in ((start, False), (start+1, True), (end+flight-1, True), (end+flight, False)):
        hidden_at(obj, f, not visible)
    if not ripples:
        return
    for i, f0 in enumerate(range(start+flight, end+flight-5, 10)):
        x, y, _ = lip(f0-flight)
        wave = liquid(tube('Surface ripple', arc(1, .2+i, 4.9+i, 0), .052, '#fff0bd', parent))
        for f in range(f0, f0+16):
            t = (f-f0)/15
            key(wave, f, (x+distance, y, level(f)+.015))
            scale_at(wave, f, (1+1.6*t, 1+1.6*t, 1) if 0 < t < 1 else (0, 0, 0))
            wave.data.bevel_depth = .094*(1-t)
            wave.data.keyframe_insert(data_path='bevel_depth', frame=f)


def tip(vessel, plane, profile, lip, contact, start, end, *, approach, retreat, offset):
    """Tip a jug or bowl around its low lip. Approach from the signed X offset."""
    radius, height = profile[-1]
    angles = tip_angles([(r, z-height) for r, z in profile], start, end, contact)
    direction = -1 if offset > 0 else 1
    for f in FRAMES:
        reach, leave = ease(f, approach, start), ease(f, *retreat)
        theta = angles.get(f, contact*reach if f < start else pi/2*(1-leave))
        x, y, z = lip
        x += offset*(1-reach+leave)
        key(vessel, f, (x-direction*(radius*cos(theta)+height*sin(theta)), y,
                        z+radius*sin(theta)-height*cos(theta)), (0, direction*theta, 0))
        head = radius*sin(contact-theta)/cos(contact) if f < start else 0
        if f >= end:
            head = height-profile[0][1]+radius
        set_level(plane, f, z-head)
    return angles
