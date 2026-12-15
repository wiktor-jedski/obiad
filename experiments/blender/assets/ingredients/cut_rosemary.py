"""Stripped rosemary leaves sliced across the midrib; flat undersides rest on the board."""

from core.primitives import sections


def needle(parent=None, *, tip=False, silver=False):
    profile = ((0, .13), (.72, .11), (1.07, .018)) if tip else ((-1.07, .045), (-.6, .124), (0, .13))
    rings = [[(r*x, y, z) for x, z in ((-1, .06), (-.68, 0), (.68, 0), (1, .06), (0, .131))]
             for y, r in profile]
    return sections('Rosemary needle', rings, '#91a972' if silver else '#356442', parent, .016)
