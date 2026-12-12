"""Prepared mushroom slices with distinct cap, gill pockets and cut faces."""

from math import cos, pi, sin

from core.primitives import cutout, group, tube

SKIN = '#884629'
FLESH = '#ffcf8d'


def slice_mushroom(name, size, angle, loc, parent=None, *, skin=SKIN, flesh=FLESH):
    # The gill pockets and toasted skin are exposed around the inset cut face.
    root = group(name, loc, parent)
    root['body'] = name
    root.rotation_euler.z = angle
    for inside in (False, True):
        rx, ry = (1.66, 1.23) if inside else (1.9, 1.53)
        arc_pts = [(rx*cos(a), .15 + ry*sin(a)) for a in (pi*i/24 for i in range(25))]
        side = [(-rx+.04, -.12), (-rx+.21, -.19), (-.83, .11), (-.54, .12)] if inside else [
            (-1.84, -.32), (-1.64, -.48), (-1.36, -.45), (-.58, -.28)]
        stem = [(-.59, -.54), (-.69, -1.28), (-.52, -1.45), (.41, -1.45), (.55, -1.32), (.49, -.48)]
        outline = arc_pts + side + stem + [(-x, y) for x, y in reversed(side)]
        cutout(name + (' flesh' if inside else ' skin'), [(size*x, size*y) for x, y in outline],
               -.25 if inside else -.36, .36 if inside else .24,
               flesh if inside else skin, root, .062)
    for x in (-.39, .03, .31):
        tube('Stem fibre', [(x*size, -.46*size, .357), ((x-.05)*size, -1.18*size, .357)],
             .026, '#d89052', root)
    return root
