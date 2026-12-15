"""Short rosemary shoots; paired, upturned lancets along a curved stem."""

from math import cos, sin

from core.materials import mat, tint
from core.primitives import group, mesh, tube


def rosemary(parent, *, length, height, state):
    sprig = group('Rosemary', parent=parent)
    palette = []
    for green, brown in (('#24572f', '#434321'), ('#478336', '#68602a'), ('#8fb343', '#979048')):
        if state == 'baking':
            palette.append(tint(green, [(43, green), (66, brown)]))
        else:
            palette.append(mat(brown if state == 'baked' else green))

    def stem(t):
        x = (t-.5)*length
        return x, .064*sin(t*8), height(x)+.096

    tube('Rosemary stem', [stem(i/24) for i in range(25)], .091, '#856135', sprig)
    verts, faces = [], []
    count = int((length-1)*3.1)
    for i in range(count):
        x, y, z = stem(.06+i*.92/count)
        for side in (-1, 1):
            u = min(length/2-x, .85+.25*sin(2*i+side))
            v = side*(.55+.074*cos(3*i))*min(1, 2*u)
            h = (.28+.13*sin(i*2)) if i%2 else .81
            a = len(verts)
            for k, w in ((0, .03), (.41, .113), (.85, .075), (1, .012)):
                for dx, dy, dz in ((0, -w, 0), (0, 0, .038), (0, w, 0), (0, 0, -.038)):
                    verts.append((x+k*u+dx, y+v*k+dy, z+k*h+.052*sin(k*3)+dz))
            for b in range(a, a+12, 4):
                for j in range(4):
                    c = b+(j+1)%4
                    faces.append((b+j, c, c+4, b+j+4))
            faces.extend(((a, a+1, a+2, a+3), (a+12, a+13, a+14, a+15)))
    blades = mesh('Rosemary needles', verts, faces, palette[0], parent=sprig, smooth=True)
    for color in palette[1:]:
        blades.data.materials.append(color)
    for face in blades.data.polygons:
        face.material_index = (face.index//14)%3
    return sprig
