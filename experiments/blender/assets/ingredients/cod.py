"""Skinless cod loins. The oblique chevrons follow the myotomes across both faces."""

from math import sin
from random import Random

from core.materials import mat, tint
from core.primitives import box, group, sections

HALF = 1.44
LENGTH = 7.8
RAW = ('#f5dccc','#fff6df','#eab5a9','#f2d1bd')
FROZEN = ('#c4d6da','#f0f9ff','#a3b8c5','#a5bfc9')
FLOUR = ('#fff3d6','#ffffec','#eccf9e','#f6e5c4')
GOLDEN = ('#e4912e','#ffd072','#9b4416','#c46719')


def _width(index,x):
    u = (x+LENGTH/2)/LENGTH+index%2
    return 3.32-.43*(u-.64)**2+.08*sin(4*u+index//2)


def top(y):
    return HALF-.13*(y/2.5)**2


def cod(index, parent=None, *, colors=RAW, transitions=None, seasoned=False):
    piece = group('Cod portion',parent=parent)
    piece['body'] = piece.name
    rings = []
    for i in range(33):
        x = LENGTH*(i/32-.5)
        w = _width(index,x)
        ring = []
        for side in (-1,1):
            for k in range(17):
                u = side*(k/8-1)
                y = u*w
                dx = (.64*abs(u)-.19*u+.053*sin(9*u+i)) * min(1,i/5,(32-i)/5)
                height = top(y)-.38*abs(u)**10-.044*(i%4==0)*sin(i*.1)**2
                ring.append((x+dx,y,side*height))
            ring.extend(((x+dx,y*1.024,.67*side),(x+dx,y*1.016,-.67*side)))
        rings.append(ring)
    body = sections('Cod loin',rings,colors[0],piece,.11)
    body.data.materials.clear()
    for side in range(2):
        for i, shade in enumerate(colors):
            keys = [(f,palette[i]) for f,palette in transitions[side]] if transitions else []
            material = tint(shade,keys) if keys else mat(shade)
            body.data.materials.append(material)
    for face in body.data.polygons:
        if face.index<2:
            face.material_index = 3
            continue
        i,k = divmod(face.index-2,38)
        band = k%19
        shade = 3 if band>=16 else 1 if i%4==0 else 2 if band in (7,8) else 0
        if colors==GOLDEN and (i+13*k)%17<3:
            shade = 2
        face.material_index = 4*(k//19)+shade
    if seasoned:
        rng = Random(index+633)
        for i in range(18):
            x,y = rng.uniform(-3.45,3.45),rng.uniform(-1.89,1.89)
            grain = box('Pepper flake' if i%2 else 'Salt chip',(x,y,top(y)+.052),(.2,.17,.13),
                        '#43291c' if i%2 else '#fffef3',.03,piece,(.12,.17,i))
            grain['role'] = 'particle'
    return piece
