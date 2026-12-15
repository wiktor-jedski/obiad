"""Full-width cork trivet with two recessed rings. The seating plane is Z=0."""

from math import tau

from core.primitives import arc, cyl, group, tube


def trivet(x=0):
    mat = group('Insulating trivet', (x, 0, 0))
    cyl('Cork mat', (0, 0, -.75), 15.58, 1.5, '#be8453', .26, mat, n=96)
    for r in (13.8, 14.85):
        tube('Cork groove', arc(r, 0, tau, -.08, 96), .106, '#965837', mat)
    return mat
