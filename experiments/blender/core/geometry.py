"""World-space triangle geometry shared by placement and frame validation."""

from itertools import pairwise
from math import pi

import numpy as np
from mathutils.bvhtree import BVHTree


def capacity(profile):
    """Volume in ml of an upright vessel with (radius, height) pairs in cm."""
    return pi/3 * sum((r*r + r*s + s*s)*(top-bottom)
                      for (r, bottom), (s, top) in pairwise(profile))


class Surface:
    def __init__(self, points, faces):
        self.points = points
        self.faces = faces
        self.lo = points.min(axis=0)
        self.hi = points.max(axis=0)
        self._tree = None

    @classmethod
    def evaluated(cls, obj, graph):
        ev = obj.evaluated_get(graph)
        data = ev.to_mesh()
        try:
            verts = np.empty((len(data.vertices), 3), dtype=np.float32)
            if not len(verts):
                return None
            data.vertices.foreach_get('co', verts.ravel())
            transform = np.array(ev.matrix_world)
            faces = np.empty((len(data.loop_triangles), 3), dtype=np.int32)
            data.loop_triangles.foreach_get('vertices', faces.ravel())
            return cls(verts @ transform[:3, :3].T + transform[:3, 3], faces)
        finally:
            ev.to_mesh_clear()

    @property
    def tree(self):
        if self._tree is None:
            self._tree = BVHTree.FromPolygons(self.points, self.faces, all_triangles=True)
        return self._tree

    def shifted(self, z):
        return Surface(self.points + (0, 0, z), self.faces)

    def drop(self, floor, settled):
        """Find the first supported pose by lowering a rigid cut in steps smaller than its thinnest layer."""
        near = [s for s in settled if (s.lo[:2] < self.hi[:2]).all() and (s.hi[:2] > self.lo[:2]).all()]
        low = floor - self.lo[2]
        high = max(floor, max((s.hi[2] for s in near), default=floor)) - self.lo[2]

        def hits(z):
            probe = self.shifted(z)
            return any(s.hi[2] >= probe.lo[2] and s.tree.overlap(probe.tree) for s in near)

        while high > low:
            below = max(low, high-.24)
            if hits(below):
                while high-below > .006:
                    mid = (below+high)/2
                    if hits(mid):
                        below = mid
                    else:
                        high = mid
                break
            high = below
        settled.append(self.shifted(high))
        return high
