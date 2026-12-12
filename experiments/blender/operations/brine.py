"""Dissolve coarse salt, roll both cut faces in the bath, and pour the retained brine."""

from math import atan, cos, pi, sin, sqrt, tan, tau

from assets.containers.food_box import BASIN, BATH, FLOOR, container
from assets.ingredients.cabbage import fresh_quarter
from assets.ingredients.seasoning import salt_crystal
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import arc, group, tube
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import liquid, set_level
from effects.tray_water import pool, tipping_pool
from operations.leaf_work import arch, poses
from operations.pour import flow
from operations.spoon_work import stirring_spoon

# One cup in the narrow tray. Dissolution and then carry-off change its depth.
WATER_DEPTH = 237/(4*BATH.x*BATH.y)
BRINE_DEPTH = .98
RESERVED_DEPTH = .87
HEEL = -14.48
LANES = (10.02, 3.34, -3.34, -10.02)


def _brine():
    return translucent('Cool brine', WATER, .62)


def _crystals():
    # Coarse grains in a small cone: salt at the outside dissolves first.
    grains = group('Salt eddy')
    for layer in range(4):
        for ring in range(4-layer):
            count = max(1, ring*6)
            for i in range(count):
                angle = tau*i/count+layer*.53
                r = .69*ring
                grain = salt_crystal(grains, (r*cos(angle), r*sin(angle), .76+layer*.69), angle+.36)
                grain['role'] = 'particle'
                grain['body'] = grain.name
                start = 25 + (3-ring)*12 + i%6 + layer*2
                scale_at(grain, start, (1,)*3)
                scale_at(grain, start+17, (0,)*3)
    for f in FRAMES:
        key(grains, f, rot=(0, 0, tau*1.78*ease(f, 24, 93)))


def mix_brine(view):
    tray = container(BATH)
    water = pool(tray, BATH, 'Salt water', _brine(), 1)
    scale_at(water, 1, (1, 1, WATER_DEPTH))
    scale_at(water, 86, (1, 1, BRINE_DEPTH))
    _crystals()
    stirring_spoon(20, 86, height=2.74, path=(5.65, 3.75), turns=2)
    for i, radius in enumerate((2.64, 3.02, 3.29)):
        wave = liquid(tube('Stirred brine', arc(radius, i*2.2, i*2.2+1.47, 0), .053, '#c1f3fc'))
        for f in FRAMES:
            h = WATER_DEPTH+(BRINE_DEPTH-WATER_DEPTH)*ease(f, 1, 86)
            key(wave, f, (0, 0, FLOOR+h+.025), (0, 0, 2*tau*ease(f, 22, 94)))
            w = ease(f, 19, 30)-ease(f, 79, 99)
            scale_at(wave, f, (w, w, w))
    camera((.48, 0, 4.65), 38, 42 if view == 'main' else 57, 8)


def _rest(blades):
    return FLOOR - min(xyz[:, 2].min() for _, xyz in blades)


def dip_quarters(view):
    tray_y, basin_y = -13.6, 6.85
    tray = container(BATH, (0, tray_y, 0))
    container(BASIN, (0, basin_y, 0))
    water = pool(tray, BATH, 'Salt water', _brine(), 1)
    for i, lane in enumerate(LANES):
        root, blades = fresh_quarter()
        seated = _rest(blades)
        start = 3 + 22*i
        edge = blades[-1][1]
        tracks = [{}, {}]
        picks = [edge[((edge[:, 0]-x)**2+(edge[:, 1]+4)**2).argmin()] for x in (11, 19)]
        for f in FRAMES:
            entry = ease(f, start-7, start)
            dip = ease(f, start, start+5)
            roll = ease(f, start+5, start+11)
            lift = ease(f, start+11, start+16)
            transfer = ease(f, start+15, start+24)
            lower = ease(f, start+23, start+28)
            angle = (.75+.5*roll+.75*ease(f, start+12, start+20))*pi
            x = HEEL+(48*(1-entry) if i else 0)
            y = tray_y+(basin_y+lane-tray_y)*transfer
            z = FLOOR+.052+5.41*(1-dip)+(11.37-FLOOR-.052)*lift-(11.37-seated)*lower
            key(root, f, (x, y, z), (angle, 0, 0))
            for track, (s, u, v) in zip(tracks, picks, strict=True):
                track[f] = x+s, y+u*cos(angle)-v*sin(angle), z+u*sin(angle)+v*cos(angle)
        for j, track in enumerate(tracks):
            runoff(track, start+13+j, start+23+j)
        base = BRINE_DEPTH+(RESERVED_DEPTH-BRINE_DEPTH)*i/4
        scale_at(water, start, (1, 1, base))
        scale_at(water, start+6, (1, 1, base+.23))
        scale_at(water, start+11, (1, 1, base+.23))
        scale_at(water, start+16, (1, 1, base+(RESERVED_DEPTH-BRINE_DEPTH)/4))
    camera((0, 0, 5.88), 55, 34 if view == 'main' else 43, 4)


def _pour_tray(start, end, lip_y, lip_z):
    tray = container(BATH)
    plane = tipping_pool(tray, BATH, _brine())
    depth = BATH.rim-FLOOR
    area = 2*BATH.y*RESERVED_DEPTH
    contact = atan(.5*depth**2/area)
    angles = {}
    for f in FRAMES:
        reach, leave = ease(f, 1, start), ease(f, end+4, end+21)
        if f < start:
            angle = contact*reach
            # A trapezoid becomes a triangle once the high edge goes dry.
            rise = RESERVED_DEPTH+BATH.y*tan(angle)
            if rise > 2*RESERVED_DEPTH:
                rise = sqrt(2*area*tan(angle))
        elif f < end:
            angle = atan(.5*depth**2/(area*(1-ease(f, start, end))))
            rise = depth
        else:
            angle, rise = pi/2*(1-leave), -10
        if start <= f <= end:
            angles[f] = angle
        y = lip_y+4.21*(1-reach)+26*leave
        z = lip_z+11*leave
        key(tray, f, (0, y+BATH.y*cos(angle)+BATH.rim*sin(angle),
                      z+BATH.y*sin(angle)-BATH.rim*cos(angle)), (angle, 0, 0))
        set_level(plane, f, z+(rise-depth)*cos(angle) if f < end else -2)
    return angles


def soak(view):
    basin = container(BASIN)
    for i, lane in enumerate(LANES):
        root, blades = fresh_quarter()
        z = _rest(blades)
        key(root, 1, (HEEL, lane, z))
        key(root, 64, (HEEL, lane, z))
        if i != 3:
            continue
        # Gently test the white ribs. The blades fan as the tip doubles back.
        for j, (blade, xyz) in enumerate(blades):
            angle = 1.64 + .095*(4-j)
            half = arch(xyz, angle*.5, -.18, hinge=5.1)
            poses(blade, ((64, 'Soaked', xyz), (75, 'Lifting', half),
                          (89, 'Bending', arch(xyz, angle, -.18, hinge=5.1)),
                          (99, 'Lifting', half), (105, 'Soaked', xyz)))
    start, end = 19, 53
    lip_y, lip_z = .23, 12.38
    angles = _pour_tray(start, end, lip_y, lip_z)
    direction = group('Pour across long edge')
    direction.rotation_euler.z = pi/2
    for x in (-9.81, -2.37, 6.77):
        flow('Brine stream', WATER, (lip_y, -x, lip_z), -3.4, lambda _: 3.76,
             .85, angles, 5, highlight='#b0e6f4', parent=direction)
    water = pool(basin, BASIN, 'Soaking brine', _brine(), .38)
    scale_at(water, start+5, (0, 0, 0))
    scale_at(water, end+5, (1, 1, 1))
    camera((0, 0, 8.67), 51, 34 if view == 'main' else 45, 4)
