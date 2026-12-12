"""Wire strainer and its screen profile."""

from math import cos, hypot, pi, sin, sqrt, tau

from core.primitives import arc, cyl, group, lathe, tube


def wire_height(r):
    return 4*(r/5.7)**2.6


def strainer(steel):
    basket = group('Strainer')
    # Press a square wire cloth into a bowl. The open cells show the grains behind
    # the front wall, with the two sets of wire soldered together at crossings.
    cloth = None
    for axis in (0, 1):
        for i in range(-16, 17):
            x = i*.34
            dy = sqrt(5.7**2-x*x)
            points = []
            for j in range(49):
                y = dy*(j/24-1)
                z = wire_height(hypot(x, y))
                points.append((x, y, z) if axis else (y, x, z))
            if cloth is None:
                cloth = tube('Wire mesh', points, .039, steel, basket)
                cloth.data.bevel_resolution = 0
            else:
                spline = cloth.data.splines.new('POLY')
                spline.points.add(len(points)-1)
                for p, xyz in zip(spline.points, points):
                    p.co = (*xyz, 1)
    cloth['cavity'] = [(5.7*(i/40)**(1/2.6), i/10) for i in range(41)]
    basket['wall'] = cloth.name
    tube('Rolled sieve rim', arc(5.7, 0, tau, 4, 112), .21, steel, basket)
    tube('Rim piping', arc(5.56, 0, tau, 3.68, 112), .089, '#658493', basket)
    rest = [(-5.49, -1.42, 4)]
    rest.extend((-6.15-1.08*sin(t), -1.42*cos(t), 4.09+.13*sin(t)) for t in (i*pi/32 for i in range(33)))
    tube('Bowl rest', [*rest, (-5.49, 1.42, 4)], .123, steel, basket)
    grip = group('Sieve handle', (5.5, 0, 4), basket)
    grip.rotation_euler.y = -.19
    for sign in (-1, 1):
        tube('Handle fork', [(0, sign*1.32, 0), (.44, sign*1.16, 0), (1.8, sign*.39, 0),
                             (2.43, sign*.29, 0)], .154, steel, grip)
    cyl('Steel collar', (2.23, 0, 0), .565, .83, steel, .069, grip, (0, pi/2, 0))
    handle = lathe('Walnut handle', [(0, 2.54), (.58, 2.54), (.65, 2.65), (.65, 3.02),
                                    (.56, 4.21), (.59, 5.94), (.76, 8.3), (.72, 8.71),
                                    (.6, 8.96), (.33, 9.13), (0, 9.18)], '#ac623b', parent=grip)
    handle.rotation_euler.y = pi/2
    for x, r in ((2.91, .646), (8.47, .74)):
        tube('Wood inlay', [(x, y, z) for y, z, _ in arc(r, 0, tau, 0, 48)], .046, '#eab073', grip)
    return basket
