"""Round cabbage, from curled wrapper leaves to loosely tangled chiffonade."""

from math import cos, pi, sin, sqrt
from random import Random

from assets.cookware.salad_bowl import FLOOR
from assets.ingredients.peels import skin
from core.materials import mat
from core.primitives import mesh

SAVOY = ('#458440', '#91bd4e', '#b4d664', '#dded99', '#78b23d', '#eff2b9')
GREEN = ('#7ca844', '#aac762', '#d2e382', '#e6efa2', '#91b843', '#f7f8cf')
WILTED = ('#66812e', '#a8b646', '#b5c951', '#d5d975', '#8aa53b', '#ede690')
PITCH = .86


def bundle(i, parent=None, *, savoy=True, cooked=False):
    """One tuft of twelve springy ribbons; origin under the middle of the cut."""
    colors = WILTED if cooked else SAVOY if savoy else GREEN
    verts, faces, shades = [], [], []
    rng = Random(231+i)
    for layer in range(12):
        start = len(verts)
        off = (layer%4-1.5)*.64
        a = rng.uniform(-.38, .38)
        length = rng.uniform(4.5, 6.6)
        phase = rng.uniform(0, 6)
        thickness = .12 if cooked else .17
        for j in range(15):
            t = j/14-.5
            x = t*length
            curl = .28*sin(9*t+phase)+.1*cos(28*t+i)
            z = (layer//4)*.43+.195*(1+sin(11*t+phase))+.52*t*t
            if cooked:
                z *= .61
            for w, dz in ((-.28, 0), (.28, 0), (.28, thickness), (-.28, thickness)):
                y = curl+w*(1+.21*sin(17*t+phase))
                verts.append((x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)+off,
                              z+dz+w*.46*sin(13*t+phase)))
            if j:
                for side in range(4):
                    p = start+4*(j-1)
                    u, v = p+side, p+(side+1)%4
                    faces.append((u, v, v+4, u+4))
                    shades.append(5 if side == 1 and layer%3 == 0 else (layer+2*i)%5)
        faces.extend((range(start, start+4), range(start+56, start+60)))
        shades.extend((5, 5))
    low = min(z for _, _, z in verts)
    piece = mesh('Cabbage ribbons', [(x, y, z-low) for x, y, z in verts], faces, colors[0],
                 parent=parent, smooth=True)
    for color in colors[1:]:
        piece.data.materials.append(mat(color))
    for face, shade in zip(piece.data.polygons, shades, strict=True):
        face.material_index = shade
    piece['role'] = 'soft'
    return piece


def shredded(parent, *, savoy=True, cooked=False):
    """Two interleaving courses around a higher central tuft, in salad bowl coordinates."""
    pieces = []
    for first, count, r, height in ((0, 10, 6.86, 0), (10, 5, 2.98, 0),
                                     (15, 7, 5.34, .96), (22, 2, 1.38, 1.67)):
        for i in range(first, first+count):
            a = (i-first)*2*pi/count + .4*sin(i*.27)
            piece = bundle(i, parent, savoy=savoy, cooked=cooked)
            piece.location = (r*cos(a), r*sin(a), FLOOR+height*(.64 if cooked else 1))
            piece.rotation_euler.z = a+pi/2+.24*sin(i)
            pieces.append(piece)
    return pieces


def heart(i, *, savoy):
    """A half-head laid on its cut face. Each lane opens at the blade contact."""
    colors = SAVOY if savoy else GREEN
    verts, faces, shades = [], [], []
    previous = None
    for k in range(5):
        y = (i-5.5+(k-2)*.247)*PITCH
        r = sqrt(max(.01, 1-(y/5.23)**2))
        base = len(verts)
        for j in range(33):
            a = pi*j/32
            wrinkle = .09*sin(17*a+5*y)+.07*sin(8*a-4*y) if savoy else .02*sin(7*a+4*y)
            u = r*(1+wrinkle*.26)
            verts.append((6.45*u*cos(a), y, 5.52*u*sin(a)))
            if k and j:
                p = base+j
                faces.append((p-1, p, previous+j, previous+j-1))
                shades.append(5 if j == 17 or (j+2*k)%13 == 0 else (j//6+i//4)%3)
        if k:
            faces.append((base, base+32, previous+32, previous))
            shades.append(3)
        previous = base
        if k in (0, 4):
            for layer in range(1, 10):
                for j in range(33):
                    x, _, z = verts[base+j]
                    f = (10-layer)/10
                    verts.append((x*f, y, z*f))
                    if j:
                        p = len(verts)-1
                        faces.append((p-1, p, p-33, p-34))
                        shades.append(5 if layer%2 else 2 if layer < 6 else 3)
            faces.append(tuple(range(len(verts)-33, len(verts))))
            shades.append(5)
    piece = mesh('Cabbage heart', verts, faces, colors[0], smooth=True)
    for color in colors[1:]:
        piece.data.materials.append(mat(color))
    for face, shade in zip(piece.data.polygons, shades, strict=True):
        face.material_index = shade
    piece['role'] = 'soft'
    return piece


def wrapper(parent, i, *, damaged=False):
    """Crinkled, overlapping outer blade with a branching network of pale veins."""
    angle = (-.36 if i else pi+.36) if damaged else i*pi/4
    r = 6.77 if damaged else 6.29+.15*sin(i*2.7)

    def position(t, s, phase=0):
        a = (.022+.94*t)*pi
        edge = abs(2*s)
        pucker = .18*sin(39*t+i)*cos(32*s-11*t)+.07*sin(62*t+17*s)
        radial = r+pucker+.26*edge**3*cos(18*t+i)+.24*sin(pi*t)
        spread = s*(2.03 if damaged else 1.24)+.19*sin(4*t+i)
        along = radial*sin(a)*cos(spread)
        across = radial*sin(a)*sin(spread)
        height = 6.13+radial*.9*cos(a)
        loose = max(0, min(1, phase*2.25-1.25*t))
        loose = loose*loose*(3-2*loose)
        along += (8.22+10.56*(1-t)-along)*loose+3.1*sin(pi*loose)
        across += (s*10.8*sin(a)**.46-across)*loose
        flat = .22+.71*edge**2+.73*(1-t)**5+pucker
        height += (flat-height)*loose+1.23*sin(pi*loose)
        return along*cos(angle)-across*sin(angle), along*sin(angle)+across*cos(angle), max(.026, height)

    shades = ('#628538', '#835429', '#d2db79') if damaged else (SAVOY[i%3], '#71a734', '#e4f29b')
    name = 'Bruised leaf' if damaged else 'Savoy leaf'
    sheet, uv = skin(name, parent, shades, position, rows=40, columns=24)
    for face in sheet.data.polygons:
        t, s = uv[face.vertices[0]]
        if abs(s+.02) < .024+.056*t*t or abs(sin(22*t+6*abs(s)+i)) < .082:
            face.material_index = 2
        elif damaged and ((t-.42)**2+(s+.24)**2 < .017 or (t-.26)**2+(s-.18)**2 < .011):
            face.material_index = 1
        else:
            face.material_index = 0
    return sheet, uv, position
