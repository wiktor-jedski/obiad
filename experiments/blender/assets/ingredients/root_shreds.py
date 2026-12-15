"""Coarse ribbons cut from a peeled root, bundled as a loose pinch."""

from math import cos, sin, tau
from random import Random

from assets.ingredients.peels import Root
from core.materials import mat
from core.primitives import group, mesh, sections

PARSLEY = Root('parsley root', 2.26, 10.4, '#fff0bd', ('#ccb07b', '#a0794c', '#d2b685'), 1.53)
COLORS = {'carrot': ('#f77619', '#ff9a2c'), 'parsley root': ('#fff0bd', '#e7ca81'),
          'potato': ('#ffe4a0', '#f9d078'), 'celeriac': ('#fff5dc', '#e9ddab')}


def shreds(parent, kind='carrot', seed=0):
    rng = Random(seed)
    verts, faces = [], []
    for i in range(6):
        length = rng.uniform(.98, 1.58)
        curl = rng.uniform(-.32, .32)
        skew = rng.uniform(-.38, .38)
        k = len(verts)
        for j in range(8):
            t = j/3.5-1
            x = length*t
            y = (i%3-1)*.34+skew*t+curl*t*t
            z = .076+.18*(i//3)+.08*(1+sin(4*t+i))
            w = .144*(1-.41*t*t)
            verts.extend((x, y+dy*w, z+dz*.076) for dy, dz in ((-1,-1),(1,-1),(.78,1),(-.83,1)))
            if j:
                for a in range(4):
                    p, q = k+4*j+a, k+4*j+(a+1)%4
                    faces.append((p-4,q-4,q,p))
        faces.extend(((k,k+1,k+2,k+3), (k+28,k+29,k+30,k+31)))
    body, glint = COLORS[kind]
    tuft = mesh('Coarse shreds', verts, faces, body, parent=parent)
    tuft.data.materials.append(mat(glint))
    for face in tuft.data.polygons:
        face.material_index = int(face.index%30%4 == 2)
    tuft['role'] = 'soft'
    return tuft


def feed(root):
    rings = []
    for i in range(25):
        t = .001+.998*i/24
        r, _, y = root.cross_section(t)
        rings.append([(r*cos(j*tau/32), y-root.length/2, r*sin(j*tau/32)) for j in range(32)])
    body = sections('Root feed', rings, root.flesh, None, 0)
    body['role'] = 'soft'
    return body


def open_leek():
    stalk = group('White leek')
    layers = []
    for i, color in enumerate(('#fff5cc', '#f3f5cb', '#e7f2ab', '#cfe787', '#bad46a')):
        r = .55+.31*i
        rings = []
        for j in range(17):
            rings.append([(r*sin(a*tau/48), 4.95-j*9.9/16, 1.79+r*cos(a*tau/48)) for a in range(49)])
        verts = [point for ring in rings for point in ring]
        faces = [(a,a+1,a+50,a+49) for j in range(16) for a in range(49*j,49*j+48)]
        layer = mesh('Leek layer', verts, faces, color, parent=stalk, smooth=True)
        layer['role'] = 'soft'
        layer.modifiers.new('Leaf', 'SOLIDIFY').thickness = .065
        layer.shape_key_add(name='Closed')
        shape = layer.shape_key_add(name='Spread leaves')
        for k, point in enumerate(shape.data):
            t = (k//49)/16
            a = (k%49)/48
            angle = tau*a+(.16+.27*i)*t**1.5*(1-2*a)
            radius = r+i*.19*t*t
            point.co.x = radius*sin(angle)
            point.co.z = 1.79+(r if cos(angle)<0 else radius)*cos(angle)
        layers.append(shape)
    return stalk, layers
