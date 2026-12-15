"""Meter one crêpe, then carry its running edge around the hot base."""

from math import cos, pi, sin, tau

import numpy as np

from assets.cookware.batter_bowl import FILL, FLOOR, INTERIOR, RADIUS, RIM, batter_bowl
from assets.ingredients.crepe import PLAIN, SPINACH
from assets.utensils import sauce_ladle
from assets.utensils.pastry_brush import pastry_brush
from core.camera import camera
from core.materials import finish
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import arc, cyl, lathe, mesh, tube
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.liquids import cut_liquid, horizontal_cut, liquid, set_level
from operations.crepe_heat import BASE, HANDLE, oil_film, warm_pan
from operations.crostini import frame_camera
from operations.french_toast import COUNTER
from operations.pastry import shape_poses
from operations.pour import flow, tip_angles, volume
from operations.stock_ladle import CONTACT, DOSE

BOWL_X = -23.8
LIP = (-2.62, 0, 9.2)
FLIGHT = 4


def _partial_pour(bowl, color, level, start, end):
    """The keto batch is too shallow to immerse a ladle. Leave two portions behind."""
    profile = [(r, h-RIM) for r, h in INTERIOR]
    full = volume(profile, 0, RIM-level)
    plane = horizontal_cut('Batter', FILL, color, bowl)
    angles = {}
    for f in FRAMES:
        reach = ease(f, 9, start)-ease(f, end+4, end+17)
        lift = ease(f, 1, 10)-ease(f, end+16, end+25)
        fraction = ease(f, start, end)/3
        dose = full*(1-fraction)
        # Solve first for the spill angle, then for a level surface during
        # approach and recovery. The dry lip rises above the same volume.
        lo, hi = 0, pi/2
        for _ in range(15):
            mid = (lo+hi)/2
            if volume(profile, mid, 0) > dose:
                lo = mid
            else:
                hi = mid
        tilt = reach*hi
        if start <= f <= end:
            angles[f] = tilt
        lo, hi = 0, RIM
        for _ in range(15):
            mid = (lo+hi)/2
            if volume(profile, tilt, mid) > dose:
                lo = mid
            else:
                hi = mid
        x = LIP[0]*reach+(BOWL_X+RADIUS)*(1-reach)
        z = (COUNTER+RIM)*(1-lift)+LIP[2]*lift
        z += 5.3*(ease(f, end, end+6)-ease(f, end+16, end+25))
        key(bowl, f, (x-RADIUS*cos(tilt)-RIM*sin(tilt), 0,
                      z+RADIUS*sin(tilt)-RIM*cos(tilt)), (0, tilt, 0))
        set_level(plane, f, z-hi)
    return angles, full/3


def _ladle(bowl, color, level, start, end, stir):
    """The outside of the empty cup displaces batter until the whole lip is under."""
    cup = sauce_ladle.ladle()
    inside, outside = sauce_ladle.INTERIOR, sauce_ladle.EXTERIOR
    r, bead = sauce_ladle.RADIUS, sauce_ladle.LIP_RADIUS
    stock = liquid(cyl('Batter', (0, 0, 0), RADIUS-.024, 1, color, parent=bowl, n=96))
    mask = lathe('Cup displacement', [*outside, (outside[-1][0], bead), (0, bead)], color, parent=cup)
    cut_liquid(stock, mask, 'DIFFERENCE')
    fill = horizontal_cut('Carried batter', [(0, inside[0][1]), *inside, (0, 0)], color, cup)
    angles = tip_angles(inside, start, end, CONTACT)
    under = start-24-(12 if stir else 0)
    pickup = start-19
    immersion = level-.24
    assert immersion+outside[0][1] > FLOOR+.06
    if stir:
        ripples = [liquid(tube('Stirred wake', arc(rad, 0, .89, 0), .076, '#fff1be', bowl))
                   for rad in (5.79, 6.32)]
    for f in FRAMES:
        lower = ease(f, under-10, under)
        lift = ease(f, pickup, pickup+9)
        travel = ease(f, pickup+8, start)-ease(f, end+2, end+17)
        orbit = tau*1.35*ease(f, under, pickup)
        shift = 1.33 if stir else 0
        sx = BOWL_X+1.12+shift*cos(orbit)
        sy = shift*sin(orbit)
        a = angles.get(f, CONTACT*ease(f, start-4, start) if f < start else pi/2*(1-ease(f, end, end+9)))
        x = (sx+r)*(1-travel)+LIP[0]*travel
        z = LIP[2]+(COUNTER+immersion-LIP[2])*(lower-lift)
        z += 4.1*(ease(f, end, end+5)-ease(f, end+13, end+19))
        key(cup, f, (x-r*cos(a), sy*(1-travel), z+r*sin(a)), (0, a, 0))
        fill_fraction = ease(f, under, under+4)
        depth = .62*ease(f, under-6, under)*(1-ease(f, pickup, pickup+5))
        h = level+depth-DOSE/(pi*RADIUS**2)*fill_fraction
        if under <= f <= pickup:
            assert immersion+bead < h < RIM
        key(stock, f, (0, 0, (h+FLOOR)/2))
        scale_at(stock, f, (1, 1, h-FLOOR))
        if stir:
            for i, wake in enumerate(ripples):
                key(wake, f, (0, 0, h+.014), (0, 0, orbit-.84+i*.3))
                scale_at(wake, f, (1, 1, lower-lift))
                hidden_at(wake, f, not under <= f <= pickup)
        head = r*sin(CONTACT-a)/cos(CONTACT) if f < start else 0
        set_level(fill, f, z-head+inside[0][1]*(1-fill_fraction) if f < end else -2)
    return angles, DOSE


def _spread(pan, color, radius, start, end, amount):
    """A low-side lobe leaves a film behind it, not a sliding pancake disc."""
    n = 112
    t = np.arange(n)*tau/n
    arrive, full = start+FLIGHT, end+FLIGHT
    edge = .073*np.cos(7*t)+.059*np.sin(21*t)+.042*np.cos(37*t)

    def pose(f):
        pour = ease(f, arrive-1, full)
        ring = ease(f, full, 98)
        angle = tau*ring
        # Local +X is rotated by the skillet's handle yaw in the world.
        # Smooth both ends of the wetted sector, including the 0/2π seam.
        delta = np.abs(np.arctan2(np.sin(t-angle/2), np.cos(t-angle/2)))
        advance = np.clip((angle/2-delta+1.12)/1.12, 0, 1)
        front = advance*advance*(3-2*advance)*ease(f, full, full+7)
        front = np.maximum(front, ease(f, 89, 99))
        distance = (radius+edge)*np.sqrt(pour)*(.58+.42*front)
        depth = amount*pour/(pi*np.mean(distance**2))
        # The leading bead is deeper on the low side; the trailing film grips.
        h = depth*(1+.64*np.cos(t-angle)*np.sin(pi*ring)**.6)
        x, y = distance*np.cos(t), distance*np.sin(t)
        rings = [np.column_stack((x*s, y*s, z)) for s, z in
                 ((1, np.zeros(n)), (1, h*.61), (.984, h*.95), (.84, h),
                  (.41, depth*.7+h*.3), (.12, np.full(n, depth)))]
        return np.vstack(((0, 0, 0), *rings, (0, 0, depth)))

    faces = []
    for j in range(n):
        a, b = 1+j, 1+(j+1)%n
        faces.extend(((0, b, a), (a+5*n, b+5*n, 6*n+1)))
        for k in range(5):
            faces.append((a, b, b+n, a+n))
            a, b = a+n, b+n
    cake = liquid(mesh('Spreading batter', pose(arrive), faces, color, (0, 0, BASE), pan, smooth=True))
    shape_poses(cake, range(arrive, 100), pose, 'Flow')
    hidden_at(cake, arrive-1, True)
    hidden_at(cake, arrive, False)
    for f in range(full-2, 104):
        a = tau*ease(f, full, 98)
        lift = ease(f, full-2, full+6)-ease(f, 94, 103)
        tilt = .166*(ease(f, full, full+6)-ease(f, 90, 98))
        key(pan, f, (.72*lift*cos(a), .72*lift*sin(a), lift*3.86),
            (-tilt*sin(a), tilt*cos(a), HANDLE+.14*lift*sin(a)))
    return BASE+amount/(pi*(radius*.58)**2)


def _quick_oil(pan, radius):
    oil_film(pan, radius+.2, (2, 25))
    brush = pastry_brush(wide=True)
    for f in range(1, 38):
        t = ease(f, 2, 25)
        a = t*tau*2.15
        key(brush, f, ((radius-1.6)*t*cos(a)+32*ease(f, 28, 37),
                       (radius-1.6)*t*sin(a), BASE+6.6*ease(f, 25, 33)),
            (0, 0, a+tau/4))


def pour(view, *, diameter, level, spinach=False, stir=False, oil=False, direct=False):
    pan = warm_pan(diameter)
    radius = diameter/2-2
    if oil:
        _quick_oil(pan, radius)
    else:
        oil_film(pan, radius+.23)
    color = finish('Thin batter', SPINACH if spinach else PLAIN, .24)
    bowl = batter_bowl()
    bowl.location = (BOWL_X, 0, COUNTER)
    start = 25 if direct else 54 if oil else 47 if stir else 36
    end = start+(19 if oil else 22)
    if direct:
        angles, amount = _partial_pour(bowl, color, level, start, end)
    else:
        angles, amount = _ladle(bowl, color, level, start, end, stir)
    h = _spread(pan, color, radius, start, end, amount)
    flow('Batter stream', color, LIP, -LIP[0], lambda f: h, .98, angles, FLIGHT,
         highlight='#c5d687' if spinach else '#fff2bb', ripples=False)
    pan_steam(pan, warming=True)
    cam = camera((0, 0, 0), 62)
    for f in FRAMES:
        close = ease(f, end+5, 95)
        frame_camera(cam, f, (-5+9*close, 2.2, 5), 65-19*close, 45 if view == 'main' else 56)
