"""Boiled eggs lying lengthwise along Y, with removable shells and cut yolks."""

from math import cos, pi, sin, sqrt

from assets.ingredients.boiled_egg import RADIUS
from core.materials import mat
from core.primitives import group, sections

LENGTH = 5.6
SHELL = .082
WHITE = '#fff9e9'
YOLK = '#ffb324'


def _profile(t, *, extra=0):
    return (RADIUS+extra)*sqrt(1-t*t)*(1-.105*t)


def _ring(t, extra):
    r = _profile(t, extra=extra)
    return [(r*cos(i*pi/20), (LENGTH/2+extra)*t, r*sin(i*pi/20)) for i in range(40)]


def _whole(name, parent, color, extra):
    rings = [_ring(.999*sin(i*pi/32), extra) for i in range(-16, 17)]
    shape = sections(name, rings, color, parent)
    shape.data.shade_smooth()
    return shape


def intact_egg(parent, x, y, floor):
    """Keep the shell closed while cooking and cooling."""
    egg = _whole('Brown eggshell', parent, '#cd8451', SHELL)
    egg.location = (x, y, floor+RADIUS+SHELL+.02)
    egg['body'] = egg.name
    return egg


def boiled(parent, x, y, floor):
    """Return the supported white and two separate thin shell cups."""
    egg = group('Hard-boiled egg', (x, y, floor+RADIUS+SHELL+.012), parent)
    egg['body'] = egg.name
    white = _whole('Firm egg white', egg, WHITE, 0)
    halves = []
    for side in (-1, 1):
        shell = group('Split shell', parent=egg)
        latitudes = [side*(.004+.995*sin(i*pi/32)) for i in range(17)]
        rings = [_ring(t, SHELL) for t in reversed(latitudes)]+[_ring(t, .018) for t in latitudes]
        cup = sections('Brown eggshell', rings, '#cd8451', shell, .009)
        cup.data.materials.append(mat('#ffdfb6'))
        for face in cup.data.polygons:
            if face.index >= 642:
                face.material_index = 1
        halves.append(shell)
    return egg, white, halves


def _section(name, piece, side, lo, hi, *, yolk=False):
    rings = []
    for i in range(7):
        y = lo+(hi-lo)*i/6
        r = 1.39*sqrt(1-((y+.28)/1.435)**2) if yolk else _profile(y/(LENGTH/2))
        rings.append([(side*(r*cos(a)+(.002 if yolk else .016)), y, r*sin(a))
                      for a in ((j-12)*pi/24 for j in range(25))])
    sections(name, rings, YOLK if yolk else WHITE, piece, .016)
    if not yolk:
        piece['radius'] = max(abs(ring[12][0]) for ring in rings)


def chopped_half(side, index):
    """Five crosswise pieces per half, with yolk only in the middle."""
    piece = group('Chopped egg')
    lo = (index/5-.5)*LENGTH+.014
    hi = lo+LENGTH/5-.028
    _section('White segment', piece, side, lo, hi)
    left, right = max(lo-.014, -1.71), min(hi+.014, 1.15)
    if left < right:
        _section('Golden yolk', piece, side, left, right, yolk=True)
    return piece
