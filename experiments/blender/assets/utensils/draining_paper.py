"""An unfolded two-ply kitchen sheet for draining fried food on a platter."""

from math import cos, sin, tau

from core.materials import finish
from core.motion import scale_at
from core.primitives import mesh, sections
from effects.liquids import liquid

SURFACE = .13


def draining_paper(parent, seat):
    n = 64
    verts = []
    faces = []
    for row in range(n+1):
        for col in range(n+1):
            x, y = 21*(col/n-.5), 26*(row/n-.5)
            if row in (0, n):
                y += .055*(-1)**col
            # The near edge is pressed flat by the incoming spatula.
            margin = max(0, -x-8.9, abs(y)-11.35)
            quilt = .018*sin((row+col)*.83)*sin((row-col)*.83)
            z = SURFACE/2+quilt+margin**2*(.04+.029*sin(.8*x+.56*y))
            i = len(verts)
            verts.append((x, y, z))
            if row and col:
                faces.append((i-n-2, i-n-1, i, i-1))
    paper = mesh('Kitchen paper', verts, faces, finish('Embossed pulp', '#fffdf1', .91),
                 (0, 0, seat), parent, smooth=True)
    ply = paper.modifiers.new('Folded edge', 'SOLIDIFY')
    # Centre the two plies on the quilting so the relief contacts the dish
    # below and the underside of a cake sits at the upper crest.
    ply.thickness = SURFACE-.036
    ply.offset = 0
    return paper


def oil_patch(paper, x, y, radius, start=None):
    """The pale golden halo remains in the fibres when the cake is lifted."""
    points = []
    for i in range(64):
        a = i*tau/64
        r = radius*(1.17+.076*sin(7*a+x)+.057*cos(12*a+y)+.045*sin(19*a))
        points.append((r*cos(a), r*sin(a)))
    patch = liquid(sections('Absorbed oil', [[(u, v, h) for u, v in points]
                            for h in (SURFACE-.036, SURFACE+.022)], '#e6c583', paper))
    patch.location.xy = x, y
    if start is not None:
        scale_at(patch, start, (0, 0, 1))
        scale_at(patch, start+9, (1, 1, 1))
