"""Pass four quarters through the jet, separating the ribs before tipping to drain."""

from math import cos, sin

import numpy as np

from assets.fixtures.faucet import faucet
from assets.ingredients.cabbage import LEAVES, fresh_quarter, napa_quarter
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.timing import FRAMES
from effects.leaf_water import leaf_spray, runoff
from operations.leaf_work import arch, flat_sheet


def _blades(salted):
    if salted:
        root, leaves = napa_quarter((0, 0, 0), stuffed=False)
        sheets = [(s[0][0], flat_sheet(s[0][1], spec)) for spec, s in zip(LEAVES, leaves, strict=True)]
    else:
        root, sheets = fresh_quarter()
    blades = []
    for i, (blade, xyz) in enumerate(sheets):
        if i == 4:
            blades.append((None, xyz, None))
            continue
        pivot = xyz[xyz[:, 0] == 0, 2].mean()
        opened = arch(xyz, (4-i)*(.064 if salted else .047), pivot)
        blade.shape_key_add(name='Rest')
        pose = blade.shape_key_add(name='Washing between ribs')
        pose.data.foreach_set('co', opened.astype('f').ravel())
        blades.append((pose, xyz, opened-xyz))
    return root, blades


def wash_quarters(view, *, salted):
    _, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (6, .99), (79, .99), (85, .31)):
        key(lever, f, rot=(0, angle, 0))
    pitch = 13.35 if salted else 7.6
    heights = {f: -11 for f in FRAMES}
    for n in range(4):
        root, blades = _blades(salted)
        arrival = 12 + 22*n
        outside = blades[-1][1]
        # Sample three actual points on the lower margin for the draining beads.
        edge = [outside[np.argmin((outside[:, 0]-x)**2 + (outside[:, 1]+7)**2)]
                for x in (9, 15, 21)]
        tracks = [{}, {}, {}]
        for f in FRAMES:
            # Slow down under the jet, then make room for the following quarter.
            advance = sum(ease(f, t+4, t+18) for t in (12, 34, 56))
            drain = ease(f, 89, 105)
            lane = .36+pitch*(n-advance)+(1.5*pitch+3.1)*drain
            rinse = ease(f, arrival-10, arrival-2)-ease(f, arrival+5, arrival+13)
            tip = ease(f, arrival+2, arrival+11)-ease(f, arrival+15, arrival+24)
            a = .41*tip
            x = -7.94+2.42*(ease(f, arrival-7, arrival+7)-.5)
            z = -6.79+(0 if salted else 4.12)+1.2*rinse+2.35*tip
            key(root, f, (x, lane, z), (a, 0, 0))
            for pose, xyz, delta in blades:
                if pose:
                    pose.value = rinse
                    pose.keyframe_insert('value', frame=f)
                if abs(lane) > pitch*.61:
                    continue
                section = np.abs(xyz[:, 0]+x) < .44
                patch = xyz[section]
                if pose:
                    patch += delta[section]*rinse
                hit = np.abs(lane-.36+patch[:, 1]*cos(a)-patch[:, 2]*sin(a)) < .48
                if hit.any():
                    top = z+patch[hit, 1]*sin(a)+patch[hit, 2]*cos(a)
                    heights[f] = max(heights[f], top.max()-.08)
            for track, (s, u, v) in zip(tracks, edge, strict=True):
                track[f] = x+s, lane+u*cos(a)-v*sin(a), z+u*sin(a)+v*cos(a)
        for j, track in enumerate(tracks):
            runoff(track, arrival+1+j, arrival+15+j)
    leaf_spray(heights)
    cam = camera((5.5, 0, .35), 45, 25 if view == 'main' else 41, 5)
    if salted:
        for frame, width in ((1, 54), (12, 54), (29, 45), (89, 45), (105, 54)):
            cam.data.ortho_scale = width
            cam.data.keyframe_insert('ortho_scale', frame=frame)
