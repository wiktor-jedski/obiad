"""Black turtle beans: dented inner edge, cream hilum, dry and hydrated shapes."""

from math import cos, sin, tau
from random import Random

from core.materials import finish
from core.primitives import mesh

# Successive sections along the long axis. Flatten the two contact patches.
PROFILE = ((-.73, .19), (-.54, .77), (-.24, 1), (.24, 1), (.54, .77), (.73, .19))
HEIGHT = .94


def beans(parent, placements, *, hydrate=False):
    """Batched beans at (x, y, base, azimuth); expand about each seed's centre."""
    rng = Random(251)
    vertices, faces, shades, dry = [], [], [], []
    colors = [finish('Bean skin', shade, .31) for shade in ('#201928', '#352737', '#1b1623', '#32202a')]
    colors.append(finish('Seed scar', '#deb99b', .43))
    n = 8
    for x, y, z, a in placements:
        start = len(vertices)
        tone = rng.randrange(4)
        for i, (u, r) in enumerate(PROFILE):
            for k in range(n):
                b = tau*(k+.5)/n
                v = .48*cos(b)*r-.073*(1-abs(u))**2
                w = HEIGHT/2*(1+r*sin(b)/sin(tau*1.5/n))
                dx, dy = u*cos(a)-v*sin(a), u*sin(a)+v*cos(a)
                vertices.append((x+dx, y+dy, z+w))
                if hydrate:
                    dry.append((.83*(x+dx), .83*(y+dy), .77*(z+w)))
                if i:
                    p, q = start+i*n+k, start+i*n+(k+1)%n
                    faces.append((p-n, q-n, q, p))
                    shades.append(4 if i == 3 and k == 1 else tone)
        for offset in (0, n*(len(PROFILE)-1)):
            faces.append(tuple(range(start+offset, start+offset+n)))
            shades.append(tone)
    bed = mesh('Black beans', dry if hydrate else vertices, faces, colors[0], parent=parent, smooth=True)
    for color in colors[1:]:
        bed.data.materials.append(color)
    bed.data.polygons.foreach_set('material_index', shades)
    if hydrate:
        bed.shape_key_add(name='Dry')
        full = bed.shape_key_add(name='Soaked')
        for v, point in zip(full.data, vertices):
            v.co = point
        for f, amount in ((49, 0), (100, 1)):
            full.value = amount
            full.keyframe_insert(data_path='value', frame=f)
    return bed


def layer(rings=8, *, base=0, angle=0):
    yield 0, 0, base, angle
    for j in range(1, rings):
        radius = .28+j*1.08
        count = int(radius*tau/1.53)
        for i in range(count):
            a = angle+i*tau/count+.38*j
            yield radius*cos(a), radius*sin(a), base, a+tau/4+.095*sin(i*1.4+j)
