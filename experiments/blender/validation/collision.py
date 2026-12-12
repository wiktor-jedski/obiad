"""Measured surface crossings, containment and swept contact with vessel rims."""

import numpy as np
from mathutils import Vector

TOL = .05  # 0.5 mm: ignore grazing contact, not a through-wall pass.


def cavity(points, profile, resting):
    radii, heights = np.asarray(profile).T
    rho = np.hypot(points[:, 0], points[:, 1])
    z = points[:, 2]
    if np.min(z) < heights[0]-TOL:
        return 'below base'
    if resting and np.any(rho > radii[-1]+TOL):
        return 'outside opening at rest'
    if np.any((z < heights[-1]) & (rho > np.interp(z, heights, radii)+TOL)):
        return 'wall or outside cavity'
    return None


def crossing(before, after, profile):
    # Sweep each vertex across the rim plane, including passes between frame samples.
    rim, height = profile[-1]
    crossed = (before[:, 2] >= height) != (after[:, 2] >= height)
    if not crossed.any():
        return False
    p = before[crossed]
    delta = after[crossed]-p
    t = (height-p[:, 2])/delta[:, 2]
    hit = p[:, :2]+t[:, None]*delta[:, :2]
    return np.any(np.linalg.norm(hit, axis=1) > rim+TOL)


def embedded(points, solid):
    # Parity, not a smoothed normal: the far side of a rolled rim is not solid.
    candidates = ((points > solid.lo+TOL) & (points < solid.hi-TOL)).all(axis=1)
    ray = Vector((.59, -.21, 1.)).normalized()
    for xyz in points[candidates]:
        point = Vector(xyz)
        if solid.tree.find_nearest(point)[3] <= TOL:
            continue
        count = 0
        while True:
            hit = solid.tree.ray_cast(point, ray)[0]
            if hit is None:
                break
            point = hit + ray*.0005
            count += 1
        if count % 2:
            return True
    return False


def overlap(a, b):
    depth = np.minimum(a.hi-b.lo, b.hi-a.lo)
    if min(depth) <= TOL:
        return None
    pairs = a.tree.overlap(b.tree)
    if pairs:
        ia, ib = np.asarray(pairs).T
        ta, tb = a.points[a.faces[ia]], b.points[b.faces[ib]]
        # A flush base also returns overlapping triangles. Check whether a triangle
        # straddles the other surface rather than just touching it at an edge.
        through = np.ones(len(ta), dtype=bool)
        for first, second in ((ta, tb), (tb, ta)):
            normal = np.cross(first[:, 1]-first[:, 0], first[:, 2]-first[:, 0])
            eps = np.linalg.norm(normal, axis=1)*TOL
            ds = np.einsum('ijk,ik->ij', second-first[:, :1], normal)
            through &= (ds.min(axis=1) < -eps) & (ds.max(axis=1) > eps)
        if through.any() or embedded(a.points, b) or embedded(b.points, a):
            return 'surface intersection'
        return None
    # A closed shell can contain an entire mesh without crossing any triangle.
    for inner, outer in ((a, b), (b, a)):
        if (inner.lo >= outer.lo).all() and (inner.hi <= outer.hi).all() and embedded(inner.points[:1], outer):
            return 'enclosed by solid'
    return None
