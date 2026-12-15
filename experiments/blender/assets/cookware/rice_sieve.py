"""Line the stock basket with fine wire for long-grain rice."""

from math import pi, sqrt, tau

from assets.cookware.boiling_kettle import MESH_Z, stock_basket
from core.palette import STEEL
from core.primitives import arc, tube


def rice_sieve():
    basket = stock_basket()
    basket.rotation_euler.z = pi/2
    cloth = None

    def weave(points):
        nonlocal cloth
        if cloth is None:
            cloth = tube('Fine cloth', points, .019, STEEL, basket)
            cloth.data.bevel_resolution = 0
        else:
            spline = cloth.data.splines.new('POLY')
            spline.points.add(len(points)-1)
            for p, xyz in zip(spline.points, points):
                p.co = (*xyz, 1)

    for i in range(-52, 53):
        x = i*.256
        y = sqrt(13.45**2-x*x)
        for axis in (0, 1):
            z = MESH_Z+.025+axis*.034
            points = ((x, -y, z), (x, y, z)) if axis else ((-y, x, z), (y, x, z))
            weave(points)
    for i in range(45):
        weave(arc(13.42, 0, tau, MESH_Z+i*.24, 96))
    return basket
