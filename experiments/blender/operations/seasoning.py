"""Transfer seasoning from shaking jars or a tipping tablespoon."""

from math import hypot, pi, sin, tau
from random import Random

from mathutils import Euler, Vector

from assets.ingredients.seasoning import (
    peppercorn,
    salt_crystal,
    seasoning_flake,
    seasoning_mound,
)
from assets.utensils.shaker import shaker
from assets.utensils.tablespoon import tablespoon
from core.motion import ease, hidden_at, key, scale_at
from core.timing import LAST


def _emit(particle, frame, end=None):
    particle['role'] = 'particle'
    particle['body'] = particle.name
    hidden_at(particle, frame-1, True)
    hidden_at(particle, frame, False)
    if end is not None:
        hidden_at(particle, end-1, False)
        hidden_at(particle, end, True)


def _rock_jar(body, first, last, pepper):
    poses = {}
    for f in range(first-15, last+20):
        reach = ease(f, first-15, first) - ease(f, last, last+19)
        wave = (f-first)*tau/9
        pulse = .48*sin(wave)*reach
        # The lids face the camera as they tip; the two jars use different lanes.
        x = 18.3 - reach*(15.87 if pepper else 20.48) + pulse
        y = 5.7-4.39*reach
        if pepper:
            y = -y-2.85*sin(pi*reach)
        pos = Vector((x, y, 13.32 + pulse + reach*.81))
        rot = Euler((.58*reach, -2.23*reach+.18*pulse, 0))
        key(body, f, pos, rot)
        if first <= f <= last:
            poses[f] = pos, rot.to_matrix()
    return poses


def shake(pan, occupied, *, pepper, level=1.44, first=None, duration=23, surface=None):
    """Land on a solid surface at surface(x, y), or dissolve in liquid at level."""
    rng = Random(707 if pepper else 706)
    body, holes = shaker(pan, pepper=pepper)
    if first is None:
        first = 60 if pepper else 16
    last = first + duration
    poses = _rock_jar(body, first, last, pepper)
    # A full pot has a shorter drop than a shallow bed of sautéed vegetables.
    flight = round(11*((14.13-level)/(14.13-1.44))**.5)
    for i, f in enumerate(range(first, last+1)):
        origin, rotation = poses[f]
        # The lowest two perforations discharge as the jar rocks.
        hole = holes[2+i%2]
        start = origin+rotation @ (hole+Vector((0, 0, .37)))
        for _ in range(1000):
            x = rng.uniform(-2.2, 6.8) if pepper else rng.uniform(-6.8, 2.2)
            y = rng.uniform(-3.48, 6.38)
            if hypot(x, y) < 7.72 and all(hypot(x-a, y-b) > r+.27 for a, b, r in occupied):
                occupied.append((x, y, .29))
                break
        else:
            raise ValueError(f'No clear landing site for seasoning at frame {f}')
        particle = peppercorn(pan, start) if pepper else salt_crystal(pan, start, i)
        _emit(particle, f)
        particle['inside'] = pan['wall']
        landing = surface(x, y) if surface is not None else level
        end = Vector((x, y, landing))
        for dt in range(flight+1):
            t = dt/flight
            pos = start.lerp(end, t)
            pos.x -= 2.8*t*(1-t)
            pos.y -= 3.7*t*(1-t)
            pos.z = start.z-(start.z-landing)*(.74*t+.26*t*t)
            key(particle, f+dt, pos)
        if surface is not None:
            continue
        # Salt dissolves; pepper sinks just beneath the surface.
        key(particle, f+flight+8, (x, y, level-.47))
        if not pepper:
            scale_at(particle, f+flight, (1,)*3)
            scale_at(particle, f+flight+8, (0,)*3)


def _tip_spoon(spoon, heap):
    poses = {}
    for f in range(53, LAST+1):
        tilt = 2.14*ease(f, 66, 92)-2.14*ease(f, 94, LAST)
        pos = Vector((3.94+28*(1-ease(f, 53, 68)+ease(f, 94, LAST)), 1.87, 14.54))
        key(spoon, f, pos, (tilt, 0, 0))
        poses[f] = pos, Euler((tilt, 0, 0)).to_matrix()
    for f in range(77, 95):
        amount = ease(f, 77, 94)
        key(heap, f, (0, -1.67*amount, .49*amount))
        scale_at(heap, f, (1-amount,)*3)
    return poses


def _drop_dice(poses, dice):
    dice.sort(key=lambda obj: obj.location.x)
    for i, obj in enumerate(dice):
        end = obj.location.copy()
        azimuth = obj.rotation_euler.z
        release = 75+2*i
        for f in range(53, release+1):
            pos, rot = poses[f]
            u = ease(f, release-6, release)
            offset = Vector(((i-2)*1.12, -.11-1.51*u, .99-.105*(i-2)**2+.3*u))
            start = pos+rot @ offset
            tilt = rot.to_euler().x
            key(obj, f, start, (tilt, 0, 0))
        for dt in range(1, 13):
            t = dt/12
            p = start.lerp(end, t)
            p.z = start.z+(end.z-start.z)*(.25*t+.75*t*t)
            p.y -= 4*t*(1-t)
            key(obj, release+dt, p, (tilt*(1-t), 0, azimuth*t))


def _scatter_flakes(pan, poses):
    rng = Random(808)
    for i in range(27):
        release = 85+i//3
        lane = i%3-1
        pos, rot = poses[release]
        start = pos+rot @ Vector((1.37*lane+rng.uniform(-.16, .16), -1.28, .53))
        spice = seasoning_flake(pan, start, i)
        _emit(spice, release, release+11)
        target = Vector((2.46+lane*3.1+rng.uniform(-1.18, 1.18), rng.uniform(-2.6, 5.34), 1.3))
        # The powder disperses on contact. Continue the path through the
        # unseen next sample to preserve a falling velocity until impact.
        for dt in range(13):
            t = dt/11
            p = start.lerp(target, t)
            p.z = start.z+(1.3-start.z)*(.62*t+.38*t*t)
            p.y -= 4*t*(1-t)
            key(spice, release+dt, p)
        scale_at(spice, release+9, (1,)*3)
        scale_at(spice, release+11, (0,)*3)


def spoon_seasoning(pan, dice):
    spoon = tablespoon(pan)
    heap = seasoning_mound(spoon)
    poses = _tip_spoon(spoon, heap)
    _drop_dice(poses, dice)
    _scatter_flakes(pan, poses)
