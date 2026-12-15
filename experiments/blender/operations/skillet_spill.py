"""Tip a bowl or scrape a skillet, following its inner floor, slope and moving lip."""

from math import cos, pi, sin, sqrt

import bpy
from mathutils import Matrix, Vector

from assets.utensils.turner import wooden_turner
from core.motion import ease, key
from core.timing import FRAMES
from effects.liquids import CUTTER_HALF_HEIGHT, horizontal_cut
from operations.pan_drippings import first_spill, juice_head
from operations.pour import flow, tip_angles

OIL = '#bd741a'


def spill(source, pieces, targets, origin, lip, start, end, *, oil=False, scrape=False, travel=0):
    cavity = list(bpy.data.objects[source['wall']]['cavity'])
    radius, height = cavity[-1]
    floor = cavity[0][1]
    if oil:
        profile = [(r, h-height) for r, h in cavity]
        plane = horizontal_cut('Spiced oil', [(0, floor), *cavity, (0, height)], OIL, source)
        contact = first_spill(profile, 30)
        angles = tip_angles(profile, start, end, contact)
        flow('Spiced oil stream', OIL, lip, -3.4, lambda _: 4, .58, angles, 5, ripples=False)
    else:
        contact = 1.04
        angles = {f: contact+.59*ease(f, start, end) for f in range(start, end+1)}
    poses = {}
    for f in FRAMES:
        reach, leave = ease(f, 2, start), ease(f, end+2, end+19)
        tilt = angles.get(f, contact*reach if f < start else angles[end]*(1-leave))
        rot = Matrix.Rotation(-tilt, 3, 'Y')
        loc = Vector(origin).lerp(Vector(lip)-rot@Vector((-radius, 0, height)), reach-leave)
        arc = sin(pi*(reach-leave))
        loc.z += 14*sqrt(max(0, arc)) if oil else 5*arc
        if not oil:
            loc.x += travel*ease(f, start, end)+(32-travel)*leave
        poses[f] = loc, rot, tilt
        key(source, f, loc, (0, -tilt, 0))
        if oil:
            head = juice_head(profile, tilt, 30, height) if f < start else 0
            if not tilt:
                head = height-floor-30/(pi*cavity[0][0]**2)
            level = loc.z+height*cos(tilt)-radius*sin(tilt)-head if f < end else -2
            key(plane, f, (loc.x, loc.y, level-CUTTER_HALF_HEIGHT))
    if scrape:
        blade = wooden_turner(source)
        for f in FRAMES:
            stroke = ease(f, start, end-2)
            up = 1-ease(f, start-16, start)+ease(f, end-2, end+10)
            key(blade, f, (12.9-26*stroke, 2.4*sin(2*pi*stroke)+44*up**3, floor+.18+20*up),
                (.29, 0, -pi/2))
    # The leading edge leaves first. Narrow the lanes as they reach the curved rim.
    order = sorted(range(len(pieces)), key=lambda i: pieces[i].location.x)
    for n, i in enumerate(order):
        piece = pieces[i]
        pos = piece.location.copy()
        angle = piece.rotation_euler.z
        # Loose pieces roll across the lip instead of leaving in rows.
        rolling = piece.get('rolls')
        leave = start+3+(end-start-4)*n/(len(order)-1)
        if rolling:
            lane = .44*pos.y+.22*targets[i][1]
            clearance = pos.z-floor+1.05
        else:
            leave = round(leave)
            lane = pos.y*.46
            clearance = 1.18
        edge = Vector((-sqrt((radius-.95)**2-lane**2), lane, height+clearance))
        last = int(leave)
        for f in range(1, last+1):
            loc, rot, tilt = poses[f]
            frame = leave if f == last else f
            if rolling:
                # Roll up the sloping wall, then cross the rim before free fall.
                t = max(0, 1-(leave-frame)/10)**1.5
                climb = ease(t, .07, .8)
            else:
                t = ease(f, start-5, leave)
                climb = ease(t, .64, 1)
            along = pos.lerp(edge, t)
            along.z = pos.z+(edge.z-pos.z)*climb
            if rolling:
                along.x -= 2.8*ease(t, .8, 1)
            release = loc+rot@along
            key(piece, frame, release, (0, -tilt, angle))
        for dt in range(1, 10):
            t = dt/9
            point = release.lerp(Vector(targets[i]), t)
            point.z = release.z+(targets[i][2]-release.z)*t*t
            key(piece, leave+dt, point, (.24*sin(t*pi), -tilt*(1-t), angle+t))
