"""Transfer all of a meat ragout between a pan and a bowl, including the juices."""

from math import cos, pi, sin, sqrt

import bpy
from mathutils import Matrix, Vector

from assets.appliances.hob import Heat
from assets.cookware.batter_bowl import FLOOR, INTERIOR, batter_bowl
from assets.cookware.skillet import skillet
from assets.ingredients.mince import crumble
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import cyl
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from operations.brown_mince import bed
from operations.mince_skillet import SOY, TURN
from operations.pour import flow, tip_angles, volume
from operations.preheat import skillet_hob


def _bowl_sites():
    # Four stacked layers. Settle the first pieces furthest from the spout.
    positions = []
    for layer in range(4):
        sites = []
        for i in range(60):
            r, a = 6.43*sqrt(i/60), 2.399963*i+layer*.87
            sites.append((r*cos(a), r*sin(a), FLOOR+.59+layer*1.03))
        positions.extend(sorted(sites))
    return positions


def _tilt(vessel, profile, origin, lip, start, end, depth, retreat):
    radius, height = profile[-1]
    local = [(r, z-height) for r, z in profile]
    cut = horizontal_cut('Soy pan juices', [(0, profile[0][1]), *profile, (0, height)], SOY, vessel)
    # Invert retained volume to find when the free surface first touches the low rim.
    amount = pi*profile[0][0]**2*depth
    lo, hi = 0, pi/2
    for _ in range(18):
        a = (lo+hi)/2
        if volume(local, a, 0) > amount:
            lo = a
        else:
            hi = a
    angles = tip_angles(local, start, end, hi)
    poses = {}
    for f in FRAMES:
        reach = ease(f, 6, start)
        back = ease(f, end+4, retreat)
        angle = angles.get(f, hi*reach if f < start else pi/2*(1-back))
        rotation = Matrix.Rotation(-angle, 3, 'Y')
        xyz = Vector(origin).lerp(Vector(lip)-rotation @ Vector((-radius, 0, height)), reach-back)
        xyz.z += 6*sin(pi*(reach-back))
        key(vessel, f, xyz, (0, -angle, 0))
        poses[f] = xyz, rotation
        low = xyz.z+height*cos(angle)-radius*sin(angle)
        if f < start:
            lo_z, hi_z = xyz.z, low
            for _ in range(13):
                z = (lo_z+hi_z)/2
                if volume(local, angle, low-z) > amount:
                    hi_z = z
                else:
                    lo_z = z
            low = lo_z
        set_level(cut, f, low if f < end else -2)
    return poses, angles


def _spill(pieces, sites, profile, poses, start, end):
    radius, height = profile[-1]
    pieces.sort(key=lambda p: p.location.x)
    for i, (piece, target) in enumerate(zip(pieces, sites, strict=True)):
        leave = round(start+4+(end-start-5)*i/(len(pieces)-1))
        start_pos = piece.location.copy()
        lane = start_pos.y*.34
        edge = Vector((-sqrt(radius**2-lane**2), lane, height+.77))
        for f in range(1, leave+1):
            loc, rot = poses[f]
            t = ease(f, start-7, leave)
            pos = start_pos.lerp(edge, t)
            # Slide along the base before climbing the flared wall at the lip.
            climb = ease(t, .7, 1)
            pos.z = start_pos.z+(edge.z-start_pos.z)*climb
            if radius < 10:
                pos.x = max(pos.x, -sqrt((radius-.95)**2-pos.y**2))-.95*climb
            release = loc+rot @ pos
            key(piece, f, release, (0, rot.to_euler().y, i*.7))
        for dt in range(1, 10):
            t = dt/9
            pos = release.lerp(Vector(target), t)
            pos.z = release.z+(target[2]-release.z)*t*t
            key(piece, leave+dt, pos, (0, rot.to_euler().y*(1-t), i*.7+t))


def reserve(view):
    pan = skillet()
    pan.location.x = 16
    skillet_hob(pan, Heat.MEDIUM)
    bowl = batter_bowl()
    bowl.location.x = -15
    profile = list(bpy.data.objects[pan['wall']]['cavity'])
    lip = (-12.3, 0, 12.6)
    poses, angles = _tilt(pan, profile, (16, 0, 0), lip, 25, 78, .29, 104)
    pieces = bed(None)
    for piece in pieces:
        piece.location = Matrix.Rotation(TURN, 3, 'Z') @ piece.location
    _spill(pieces, [(x-15, y, z) for x, y, z in _bowl_sites()], profile, poses, 25, 78)
    pool = liquid(cyl('Reserved sauce', (0, 0, 0), 7.15, 1, SOY, .08, bowl))
    for f in FRAMES:
        t = ease(f, 31, 84)
        key(pool, f, (0, 0, FLOOR+t*.57))
        scale_at(pool, f, (sqrt(t), sqrt(t), t*1.14))
    flow('Soy juices', SOY, lip, -2.7, lambda f: FLOOR+4.05*ease(f, 31, 84), 1.1, angles, 6)
    cam = camera((4.8, 3, 10.7), 78, 28 if view == 'main' else 41, 5)
    home = cam.location.copy()
    for f in FRAMES:
        lift = ease(f, 9, 29)-ease(f, 87, 105)
        tilt = ease(f, 46, 77)-ease(f, 84, 100)
        key(cam, f, home+Vector((-8*lift, 0, 3*lift+7*tilt)))
        cam.data.ortho_scale = 78+17*tilt
        cam.data.keyframe_insert('ortho_scale', frame=f)


def return_meat(sites):
    """Tip the reserved bowl over the rice. Return the pieces for folding."""
    bowl = batter_bowl()
    lip = (6, 0, 13.4)
    poses, angles = _tilt(bowl, INTERIOR, (19, 0, 7), lip, 16, 49, 1.14, 70)
    pieces = [crumble(None, pos, i) for i, pos in enumerate(_bowl_sites())]
    _spill(pieces, sites, INTERIOR, poses, 16, 49)
    flow('Soy juices', SOY, lip, -4.7, lambda _: 3.64, 1.02, angles, 6)
    for f in range(71, 106):
        leave = ease(f, 70, 83)
        key(bowl, f, (19+30*leave, 0, 7+2*leave))
    return pieces
