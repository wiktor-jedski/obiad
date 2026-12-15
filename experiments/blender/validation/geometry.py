"""Validate a saved timeline in world space, including selected half-frame contacts."""

import json

import bpy
import numpy as np

from assets.ingredients.cabbage import LEAVES
from core.geometry import Surface
from core.timing import LAST
from validation.collision import TOL, cavity, crossing, overlap
from validation.contacts import intentional, pile_support, prop, support
from validation.equipment import control_clearance, ladle_fill, risotto_pickup

LEAF_NAMES = {leaf.name for leaf in LEAVES}


def validate(scene, folder, *, half_frames):
    case = scene.name
    objects = [o for o in scene.objects if o.type in ('MESH', 'CURVE')]
    names = {o: prop(o, 'body') for o in objects}
    roles = {o: prop(o, 'role', 'rigid') for o in objects}
    inside = {o: prop(o, 'inside') for o in objects}
    floors = {o.name: np.array(o['cavity']) for o in objects if 'cavity' in o}
    all_pairs = set()
    flags, checked, cache, previous, rigid_scale = {}, {}, {}, {}, {}
    counts = {'samples': 0, 'bvh': 0, 'wall_samples': 0, 'sweeps': 0, 'rigid_poses': 0}

    def flag(frame, first, second, reason):
        key = (first, second, reason)
        flags.setdefault(key, []).append(frame)

    stride = 2 if half_frames else 1
    check_pile = any('land' in obj for obj in scene.objects)
    for n in range((LAST-1)*stride+1):
        frame = 1+n/stride
        scene.frame_set(int(frame), subframe=frame-int(frame))
        counts['samples'] += 1
        graph = bpy.context.evaluated_depsgraph_get()
        surfaces, bounds = {}, {}
        for o in objects:
            if o.hide_render or roles[o] == 'liquid':
                continue
            if roles[o] == 'soft' and o.name not in LEAF_NAMES:
                continue
            matrix = o.evaluated_get(graph).matrix_world
            if roles[o] == 'rigid':
                scale = matrix.to_scale()
                if (scale-rigid_scale.setdefault(o, scale)).length > 1e-4:
                    flag(frame, o.name, 'parent chain', 'changed world scale')
                counts['rigid_poses'] += 1
            if o not in cache or cache[o][0] != matrix or o.data.shape_keys or o.data.animation_data:
                cache[o] = matrix.copy(), Surface.evaluated(o, graph)
            s = cache[o][1]
            if s is None:
                continue
            surfaces[o] = s
            body = names[o]
            if body not in bounds:
                bounds[body] = s.lo.copy(), s.hi.copy()
            else:
                lo, hi = bounds[body]
                np.minimum(lo, s.lo, out=lo)
                np.maximum(hi, s.hi, out=hi)
            if inside[o]:
                vessel = inside[o]
                profile = floors[vessel]
                points = s.points - scene.objects[vessel].matrix_world.translation[:]
                reason = cavity(points, profile, frame == LAST)
                counts['wall_samples'] += 1
                if reason:
                    flag(frame, o.name, vessel, reason)
                if o in previous:
                    counts['sweeps'] += 1
                    if crossing(previous[o], points, profile):
                        flag(frame, o.name, vessel, 'swept rim crossing')
                previous[o] = points
        support(scene, frame, bounds, flag)
        if frame == LAST and check_pile:
            pile_support(bounds, names, surfaces, flag)
        if frame == 1 and 'Temperature control' in scene.objects:
            counts['control'] = control_clearance(scene, surfaces, flag)
        if 'Ladle cup' in scene.objects:
            ladle_fill(scene, frame, graph, flag)
        if 'Carried risotto' in scene.objects:
            risotto_pickup(scene, frame, graph, flag)
        # Broad phase on all evaluated surfaces, not just object origins or their undeformed boxes.
        keys = list(surfaces)
        lo = np.array([s.lo for s in surfaces.values()])
        hi = np.array([s.hi for s in surfaces.values()])
        order = np.argsort(lo[:, 0])
        for pos, index in enumerate(order):
            a = keys[index]
            j = order[pos+1:]
            j = j[lo[j, 0] <= hi[index, 0]]
            near = j[((lo[j, 1:] <= hi[index, 1:]) & (hi[j, 1:] >= lo[index, 1:])).all(axis=1)]
            for k in near:
                b = keys[k]
                if names[a] == names[b] and not (a.name in LEAF_NAMES and b.name in LEAF_NAMES):
                    continue
                pair = (a, b) if a.name < b.name else (b, a)
                all_pairs.add(pair)
                if intentional(frame, a, b, {names[a], names[b]}):
                    continue
                sa, sb = (surfaces[p] for p in pair)
                last = checked.get(pair)
                if last and last[0] is sa and last[1] is sb:
                    reason = last[2]
                else:
                    reason = overlap(sa, sb)
                    counts['bvh'] += 1
                    checked[pair] = sa, sb, reason
                if reason:
                    flag(frame, pair[0].name, pair[1].name, reason)
    findings = [{'case': case, 'frame': frames[0], 'last': frames[-1], 'count': len(frames),
                 'pair': [a, b], 'reason': why} for (a, b, why), frames in flags.items()]
    report = {'case': case, **counts, 'candidate_pairs': len(all_pairs), 'tolerance_cm': TOL,
              'excluded': [o.name for o in objects if roles[o] != 'rigid' and o.name not in LEAF_NAMES], 'flags': findings}
    (folder / 'geometry.json').write_text(json.dumps(report, indent=2))
    print(case, counts, 'flags:', len(findings), flush=True)
    for finding in findings[:10]:
        print(finding)
    return findings
