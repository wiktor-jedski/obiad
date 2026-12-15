"""A low baking-paper liner creased up inside the rolled lip."""

from math import ceil, sin

from assets.cookware.baking_sheet import FLOOR, baking_sheet
from core.primitives import mesh

PAPER = FLOOR+.065


def _creases(span, edge):
    n = ceil(span)-1
    return [-span-edge, -span, *range(-n, n+1), span, span+edge]


def lined_sheet():
    tray = baking_sheet()
    parchment(tray, FLOOR, half_width=20.76, half_depth=14.26)
    return tray


def parchment(tray, floor, *, half_width, half_depth):
    """Flat contact area plus a narrow folded margin inside the rolled lip."""
    w, d = half_width, half_depth
    xs = _creases(w, .36)
    ys = _creases(d, .38)
    verts = []
    for x in xs:
        for y in ys:
            edge = max(abs(x)-w, abs(y)-d, 0)
            corner = max(0, abs(x)-(w-1.66))*max(0, abs(y)-(d-1.46))
            fold = edge*(1.41+.38*sin(x*1.6+y)+.21*sin(2*y-x))
            verts.append((x-.007*x*corner, y-.011*y*corner, floor+.065+fold))
    n = len(ys)
    faces = [(i, i+n, i+n+1, i+1) for i in range(len(verts)-n) if i%n != n-1]
    # Build both skins explicitly so the contact plane is independent of the
    # open sheet's winding (normal recalculation on rolled edges can flip it).
    k = len(verts)
    verts += [(x, y, z-(PAPER-FLOOR)) for x, y, z in verts]
    faces += [tuple(i+k for i in reversed(face)) for face in faces]
    rim = [*range(0, k-n, n), *range(k-n, k-1), *range(k-1, n-1, -n), *range(n-1, 0, -1)]
    faces += [(rim[j-1], i, i+k, rim[j-1]+k) for j, i in enumerate(rim)]
    paper = mesh('Parchment', verts, faces, '#f3d9ac', parent=tray)
    paper['body'] = paper.name
    return paper
