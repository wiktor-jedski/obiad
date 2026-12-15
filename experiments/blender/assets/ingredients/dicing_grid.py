"""Connected slices of a trimmed carrot or boneless chicken breast, with flat bases."""

from math import cos, sin, sqrt

from core.materials import mat
from core.primitives import sections

CARROT = '#fb7020'
FRESH = '#eb9384'
COOKED = '#e79949'


def dice(parent, row, column, rows, columns, width, *, chicken=False, colors=None):
    """The outer strips follow the outline; inner knife planes are shared across cells."""
    rings = []
    for i in range(5):
        x = width*(.99*i/4-.495)
        t = (row+.5+x/width)/rows
        if chicken:
            radius = .72+.31*sin(3.43*t-.21)-.013*t**5
            crown = .67+1.49*sin(2.84*t+.33)**2
            offset = .25*sin(4*t)
        else:
            radius = .88+.12*t-.36*(1-t)**3
            crown = 1.18*radius
            offset = .09*sin(2*t)
        arc = []
        for k in range(5):
            v = column+.005+.99*k/4-columns/2
            # Keep each lengthwise cut on a single knife plane even at the taper.
            side = (columns-2)/2
            edge = max(0., abs(v)-side)
            along = v+edge*(offset/width+(.5*columns*(radius-1) if v > 0 else -.5*columns*(radius-1)))
            y = width*(along-column+(columns-1)/2)
            a = (along-offset/width)*2/(columns*radius)
            z = .17+crown*sqrt(max(0, 1-a*a))
            if chicken:
                z *= .96+.04*cos(9*a+12*t)
            arc.append((x, y, z))
        rings.append([(x, arc[0][1], 0), *arc, (x, arc[-1][1], 0)])
    if chicken:
        name = 'Chicken fillet'
        outer, flesh = colors or (FRESH, '#ffb9aa')
    else:
        name = 'Carrot dice'
        outer, flesh = CARROT, '#ff9e38'
    piece = sections(name, rings, outer, parent, .047 if chicken else .029)
    piece['body'] = piece.name
    piece.data.materials.append(mat(flesh))
    for face in piece.data.polygons:
        if face.index < 2 or (face.index-2)%7 in (0, 5):
            face.material_index = 1
    return piece
