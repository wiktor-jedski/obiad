"""A pressed feta slab assembled from close-fitting, irregular curds."""

from itertools import pairwise
from random import Random

from mathutils import Vector

from core.primitives import cutout


def _half_plane(outline, center, neighbor):
    """Keep the part of a cheese face on this curd's side of the fracture."""
    normal = neighbor-center
    midpoint = (center+neighbor)*.5
    result = []
    for a, b in pairwise([*outline, outline[0]]):
        u, v = (a-midpoint).dot(normal), (b-midpoint).dot(normal)
        if u <= 0:
            result.append(a)
        if (u < 0 < v) or (u > 0 > v):
            result.append(a.lerp(b, u/(u-v)))
    return result


def feta(*, block=False):
    """Whole 200 g block for baking or the smaller irregular salad slab."""
    if block:
        # Full-depth fractures, with broad faces for a pair of forks to pull apart.
        for i in range(5):
            for j in range(3):
                center = Vector(((i-2)*2.28, (j-1)*2.28))
                outline = [(-1.125, -1.125), (1.125, -1.125), (1.125, 1.125), (-1.125, 1.125)]
                yield cutout('Baking feta', outline, 0, 2.6, '#fffbed', None, .068), center
        return
    rng = Random(523)
    centers = [Vector((i-3.5+rng.uniform(-.41, .41), 1.23*(j-1.5)+rng.uniform(-.5, .5)))
               for j in range(4) for i in range(8)]
    for center in sorted(centers, key=lambda p: p.x):
        outline = [Vector(p) for p in ((-4.1, -2.55), (4.1, -2.55), (4.1, 2.55), (-4.1, 2.55))]
        for neighbor in centers:
            if neighbor != center:
                outline = _half_plane(outline, center, neighbor)
        shape = [(pt-center)*.98 for pt in outline]
        color = rng.choice(('#fffbed', '#fffdf8', '#fdf9e7'))
        piece = cutout('Crumbled feta', shape, -.61, rng.uniform(.47, .66), color, None, .095)
        yield piece, center
