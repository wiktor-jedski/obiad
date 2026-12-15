"""Crinkled, brine-glossed cabbage ribbons, in bulk meshes rather than loose objects."""

from math import cos, hypot, sin, sqrt
from random import Random

from assets.cookware.strainer import wire_height
from core.materials import mat, tint
from core.primitives import mesh

RAW = ('#f1e7a9', '#fff6cc', '#ced087', '#e7dc93')
COOKED = ('#e8c67d', '#f9e3a9', '#baad59', '#d2b666')


def colors(cooked=False, softening=False):
    if softening:
        return [tint(b, [(23, a), (94, b)]) for a, b in zip(RAW, COOKED)]
    return COOKED if cooked else RAW


class _Ribbons:
    def __init__(self):
        self.verts, self.faces, self.shades = [], [], []

    def ribbon(self, points, shade):
        base = len(self.verts)
        for left, right in points:
            self.verts.extend((left, right))
        for i in range(base, len(self.verts)-2, 2):
            self.faces.append((i, i+1, i+3, i+2))
            self.shades.append(shade)

    def finish(self, parent, palette, name='Sauerkraut'):
        obj = mesh(name, self.verts, self.faces, palette[0], parent=parent, smooth=True)
        for color in palette[1:]:
            obj.data.materials.append(mat(color))
        for face, color in zip(obj.data.polygons, self.shades):
            face.material_index = color
        mod = obj.modifiers.new('Leaf thickness', 'SOLIDIFY')
        mod.thickness = .074
        mod.offset = 0
        obj['role'] = 'soft'
        return obj


def heap(parent, *, radius, height, seed=10, palette=RAW, sieve=False, chopped=True):
    """Lay overlapping short strips on crossing chords. Follow the curved screen when rinsing."""
    rng = Random(seed)
    pile = _Ribbons()
    layers = max(3, round(height/.34))
    for i in range(layers):
        level = i/(layers-1)
        a = i*2.39+rng.uniform(-.26, .26)
        n = max(5, round(2*radius/.34))
        for j in range(n):
            y = (2*(j+.5)/n-1)*.92*radius
            span = sqrt(radius**2-y*y)*.97
            phase = rng.uniform(0, 6)
            width = rng.uniform(.14, .26)
            x0 = -span
            while x0 < span-.06:
                x1 = min(span, x0+rng.uniform(1.7, 3.24)) if chopped else span
                points = []
                steps = max(4, round((x1-x0)*2.83))
                for k in range(steps+1):
                    x = x0+(x1-x0)*k/steps
                    wave = .18*sin(2.78*x+phase)+.087*sin(4.5*x+a)
                    pair = []
                    for side in (-1, 1):
                        b = y+wave+side*width*(.87+.16*cos(x*3.1+phase))
                        r = hypot(x, b)
                        shrink = min(1., radius/max(.001, r))
                        r *= shrink
                        low = wire_height(r)+.11 if sieve else .042
                        high = height*(1-(.24 if sieve else .34)*(r/radius)**4)
                        fold = .16*sin(x*3.54+phase)+side*.098*cos(x*2.43+phase)
                        z = max(low, low+level*(high-low)+fold)
                        pair.append((shrink*(x*cos(a)-b*sin(a)), shrink*(x*sin(a)+b*cos(a)), z))
                    points.append(pair)
                pile.ribbon(points, rng.randrange(4))
                x0 = x1
    return pile.finish(parent, palette)


def cut_band(parent, column, row, pitch):
    """The ripples share their position and tangent across each future kerf."""
    rng = Random(647+column)
    pile = _Ribbons()
    for i in range(11):
        for j in range(10):
            phase = rng.uniform(0, 6.28)
            x = (j-4.5)*.367
            width = rng.uniform(.135, .23)
            points = []
            for k in range(6):
                y = (row+k/5)*pitch
                wriggle = .29*sin(y*1.35+phase)+.105*cos(y*3.7+phase)
                z = i*.28+.15*cos(y*2.4+phase)
                points.append([(x+wriggle+s*width, (k/5-.5)*pitch,
                                max(.045, z+s*.13*sin(y*2.39+phase))) for s in (-1, 1)])
            pile.ribbon(points, rng.randrange(4))
    return pile.finish(parent, RAW, 'Cabbage ribbons')
