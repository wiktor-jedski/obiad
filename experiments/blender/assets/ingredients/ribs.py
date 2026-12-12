"""Seasoned three-bone portions with an optional detachable forkful."""
from math import cos, pi, sin
from random import Random

from core.materials import mat
from core.primitives import ball, cyl, group, mesh, tube

# A..D have the same dimensions, but different contours, seasoning and bone lengths.
# Bone side is +Z. Turning about Y leaves the bone tips pointing to the back.
HALF = 1.85
BONE = '#ffe3b5'
LABELS = 'ABCD'


def ridge(i, x, y):
    """Local half-thickness and bone relief, including the straight grip patches."""
    wave = cos(pi*x/1.7 + .13*sin(i+y*.8))
    edge = max(0, abs(x)-4.3, abs(y)-4.1)
    h = HALF - .24*(1-wave) - .055*(1+sin(y*2+i+x)) - .83*edge**2
    if abs(y)<3.8 and wave>.92:
        h = HALF
    return h, wave


def portion(name, owner=None, *, sides=None, roasted=False, tear=False, seasoned=True):
    i = LABELS.index(name)
    rib = group('Portion '+name, parent=owner)
    rib['body'] = rib.name
    bite = group('Morsel', parent=rib) if tear else None
    if bite:
        bite['body'] = bite.name
    # Both sides of the meat have shallow grooves between bones. The final
    # forkful is a subset of this same grid; its missing faces expose the bone.
    if sides is None:
        top = underside = mat('#a14522' if roasted else '#bc5227')
    else:
        top, underside = sides
    nx, ny = 36, 24
    seam = .68
    cut_x,cut_y = 21,16

    def surface(u, v, side=1):
        x = (u-18)*5.1/18
        y = (v-12)*.41
        h, wave = ridge(i, x, y)
        if u == cut_x and tear:
            x += .16*sin(2.2*v)
        if v == cut_y and tear:
            y += .17*sin(2*u)
        y += (v/12-1)**3*(.22*sin(i+x*1.3) + .27*wave*(v/12-1))
        return x, y, side*h

    def garnish(u, v, side, radius):
        x,y,z = surface(u,v,side)
        return x, y, side*min(abs(z), HALF-radius)

    def solid(label, parent, patch):
        # Shared vertices within a face; split the side wall at the sear line.
        verts, faces, index = [], [], {}
        def vertex(a, b, layer):
            k = a, b, layer
            if k not in index:
                x, y, z = surface(a, b, layer)
                index[k] = len(verts)
                if not layer:
                    z = seam
                    # A shallow channel surrounds the actual bone. The matching
                    # forkful closes over it until the pull, then uncovers it.
                    if tear and not patch and b<cut_y and 27<=a<=33:
                        z -= 1.05 if 28<=a<=32 else .5
                verts.append((x,y,z))
            return index[k]

        cells = set()
        for a in range(nx):
            for b in range(ny):
                if not patch:
                    cells.add((a,b,-1))
                if patch == (tear and a>=cut_x and b<cut_y):
                    cells.add((a,b,1))
        for a,b,side in sorted(cells):
            quad = [(a,b),(a+1,b),(a+1,b+1),(a,b+1)]
            faces.append([vertex(x,y,side) for x,y in quad])
            if (a,b,-side) not in cells:
                faces.append([vertex(x,y,0) for x,y in quad])
            for j,(dx,dy) in enumerate([(0,-1),(1,0),(0,1),(-1,0)]):
                if (a+dx,b+dy,side) not in cells:
                    p,q = quad[j],quad[(j+1)%4]
                    faces.append([vertex(*p,0), vertex(*q,0), vertex(*q,side), vertex(*p,side)])
        flesh = mesh(label, verts, faces, top, parent=parent, smooth=True)
        flesh.data.materials.append(underside)
        if tear:
            flesh.data.materials.append(mat('#d58455'))
        for f in flesh.data.polygons:
            if tear and f.center.x>.6 and f.center.y<1.7 and -.38<=f.center.z<=seam+.001:
                f.material_index = 2
            elif f.center.z < seam-.001:
                f.material_index = 1
    solid('Rack '+name, rib, False)
    if bite:
        solid('Forkful', bite, True)
    rng = Random(107+i)
    for j in (6,18,30):
        x = (j-18)*5.1/18
        end = 6.25+rng.uniform(-.3,.42)
        cyl('Rib bone', (x,(end-5.3)/2,.12), .54, end+5.3, BONE, .17, rib, (pi/2,0,0), n=20)
        ball('Knuckle', (x,end,.12), (.8,.72,.68), BONE, rib)
        for side in (-1,1):
            for lo,hi in [(2,12),(17,22)]:
                # Curved fat caps on the bone side; narrow caramelised seams on reverse.
                u = j+side*2.7+rng.uniform(-.6,.6)
                if j==18 and side>0:
                    u = min(u,cut_x-2)
                points = [garnish(u+.48*sin(v*.46+i),v,side,.19) for v in range(lo,hi)]
                color = ('#f2b078' if roasted else '#ffc7a6') if side>0 else '#893720'
                tube('Marbling', points, .185 if side>0 else .16, color,
                     bite if bite and side>0 and j==30 and lo==2 else rib)
    if not seasoned:
        return rib, bite
    for side in (-1,1):
        for j in range(25):
            u,v = rng.uniform(2,34),rng.uniform(1,23)
            if tear and (abs(u-cut_x)<1 or abs(v-cut_y)<1):
                continue
            parent = bite if bite and side>0 and u>cut_x and v<cut_y else rib
            ball('Pepper' if j%3 else 'Salt', garnish(u,v,side,.1), (.17,.12,.1),
                 '#502e20' if j%3 else '#ffe0a6', parent, (0,0,u))
    return rib, bite
