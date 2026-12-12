"""Open 28 oz and evaporated milk tins with rolled edges and a paper band."""

from math import tau

from core.materials import finish
from core.palette import BRUSHED_STEEL
from core.primitives import arc, group, lathe, tube

RADIUS, HEIGHT = 4.65, 12.35
INSIDE = [(RADIUS, .22), (RADIUS, HEIGHT)]
SMALL_INSIDE = [(3.6, .22), (3.6, 9.5)]


def tin(color, *, small=False):
    profile = SMALL_INSIDE if small else INSIDE
    r, h = profile[-1]
    body = group('Open tin')
    metal = finish('Tinplate', BRUSHED_STEEL, .34, .41)
    outer = [(0, 0), (r+.07, 0), (r+.13, .23), (r+.11, h)]
    lathe('Can wall', [*outer, *reversed(profile), (0, .22)], metal, parent=body)
    for z in (.16, h-1.35, h-.09):
        tube('Rolled seam', arc(r+.11, 0, tau, z, 64), .142, metal, body)
    for i in range(3):
        tube('Pressed rib', arc(r+.07, 0, tau, 1.05+i*.61, 64), .11, metal, body)
    lathe('Paper wrap', [(r+.14, 2.96), (r+.14, h-1.99)], '#fff1cf', parent=body)
    for z in (2.96, h-3.18):
        lathe('Printed band', [(r+.15, z), (r+.15, z+1.19)], color, parent=body)
    return body
