"""Bone-in veal rounds. Both sawn faces meet a continuous belt of silver skin."""

from math import cos, pi, sin, tau

from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import ball, group, mesh, tube

HALF = 1.94
LANES = ((-6.19, 5.34), (6.19, 5.34), (-6.19, -5.34), (6.19, -5.34))
# Muscle, dark lobe, fascia, skin, cortical bone, marrow.
RAW = ('#d65b54', '#b13e45', '#ffe2bb', '#efaba0', '#fff1cb', '#b47361')
DUSTED = ('#ecd2b2', '#ce9982', '#fff4da', '#f4d6aa', '#fff4da', '#d2a07a')
SEARED = ('#a7491e', '#76331c', '#ed9651', '#c0652e', '#ffe5a7', '#9d592a')
BRAISED = ('#97432b', '#69271e', '#da8040', '#9b4b28', '#fbd78c', '#84391e')
N = 72


def _outline(a, index):
    ripple = .056*sin(3*a+index)+.03*cos(7*a-index)
    return (4.94*cos(a)*(1+ripple*sin(a)**2), (4.59+.14*sin(index))*sin(a)*(1+ripple))


def _section(index, stage, transitions, parent):
    # Span the marrow and bone, then interpolate from the eccentric bone to the skin.
    bx = (-1.37, .82, -.77, 1.28)[index]
    by = (.83, 1.09, -.61, -.86)[index]
    rings, labels = [], []
    for side in (-1, 1):
        rows = [[] for _ in range(10)]
        for i in range(N):
            a = tau*i/N
            x, y = _outline(a, index)
            u = 1+.08*cos(3*a+index)+.035*sin(5*a-index)
            dx, dy = u*1.7*cos(a), u*1.52*sin(a)
            zone = sin(6*a+.71*index)
            for k, r in enumerate((.59, .66, .99)):
                rows[k].append((bx+r*dx, by+r*dy, side*(HALF-.095*(k==0))))
            for k, r in enumerate((.075, .38+.055*zone, .44+.048*zone, .91+.023*zone, .963)):
                rows[k+3].append(((bx+dx)*(1-r)+x*r, (by+dy)*(1-r)+y*r, side*(HALF-.025)))
            rows[8].append((x*.995, y*.995, side*(HALF-.25)))
            rows[9].append((x, y, side*.24))
        rings.extend(rows if side < 0 else reversed(rows))
    faces = [tuple(range(N)), tuple(range(19*N, 20*N))]
    labels.extend([5, 11])
    for row in range(19):
        band = min(row, 18-row)
        for i in range(N):
            a, b = row*N+i, row*N+(i+1)%N
            faces.append((a, b, b+N, a+N))
            lobe = (i+index*5)%N
            vein = lobe in (1, 2, 19, 31, 32, 54)
            muscle = int(lobe < 19 or 31 < lobe < 54)
            color = (5, 4, 2, muscle, 2 if lobe < 25 or lobe > 59 else muscle, muscle, 2, 3, 3, 3)[band]
            if vein and 3 <= band <= 5:
                color = 2
            labels.append(color+6*(row >= 9))
    cut = mesh('Veal cross-cut', [v for ring in rings for v in ring], faces, stage[0], parent=parent)
    cut.data.materials.clear()
    for side in range(2):
        for j, shade in enumerate(stage):
            keys = [(frame, color[j]) for frame, color in transitions[side]] if transitions else []
            cut.data.materials.append(tint(shade, keys) if keys else mat(shade))
    for face, label in zip(cut.data.polygons, labels):
        face.material_index = label
        face.use_smooth = label%6 == 3


def twine(root, index, *, tie=None, untie=None):
    """The two loose ends descend around the perimeter and cinch at the front."""
    cord = group('Butcher twine', parent=root)
    cord['role'] = 'soft'
    color = '#fff6db'
    x, y = _outline(-pi/2, index)
    knot = ball('Square knot', (x, y-.16, 0), (.44, .31, .3), color, cord)
    for side in (-1, 1):
        path = []
        for i in range(N//2+1):
            a = pi/2+side*tau*i/N
            u, v = _outline(a, index)
            path.append((u*1.011, v*1.011, .06*sin(2*a)))
        path += [(side*.25, y-.23, side*.1), (side*.61, y-.37, side*.3),
                 (side*1.72, y-.29, side*.71)]
        strand = tube('Cotton twine', path, .132, color, cord)
        if tie or untie:
            strand.shape_key_add(name='Tied')
            loose = strand.shape_key_add(name='Loose ends')
            for i, p in enumerate(loose.data):
                px, py, pz = p.co
                u = i/(N//2)
                p.co = px*1.12-side*1.37*u**6, py*1.08, pz+.39*side*u
            start, end = tie or untie
            for f in range(start, end+1):
                loose.value = 1-ease(f, start+.46*(end-start), end) if tie else ease(f, start, start+.54*(end-start))
                loose.keyframe_insert('value', frame=f)
    if tie or untie:
        start, end = tie or untie
        for f in range(start, end+1):
            t = ease(f, start, end) if tie else 1-ease(f, start, end)
            lift = (3.36 if tie else -4.18)*(1-ease(t, 0, .54))
            key(cord, f, (0, 0, lift))
            key(knot, f, (x, y-.16-.34*(1-t), 0))
            scale_at(knot, f, (ease(t, .7, .99),)*3)
        if untie:
            key(cord, end+10, (0, 54, -10))
    return cord


def shank(index, loc, stage, *, transitions=None, parent=None, tied=True, tie=None, untie=None):
    root = group('Shank', loc, parent)
    root['body'] = root.name
    _section(index, stage, transitions, root)
    if tied:
        twine(root, index, tie=tie, untie=untie)
    return root
