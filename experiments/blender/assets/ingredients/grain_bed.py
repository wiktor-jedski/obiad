"""Settled buckwheat kernels batched into one mesh."""

from math import cos, hypot, sin, sqrt, tau
from random import Random

import numpy as np

from assets.cookware.strainer import wire_height
from core.geometry import Surface
from core.materials import finish, linear
from core.primitives import mesh


def grain_bed(basket, dry_frame, wet_frame):
    # Settle real triangular kernels against the curved screen and against their
    # neighbours once, then carry the entire settled bed with the moving sieve.
    rng = Random(2803)
    palette = [('#c18048', '#95572b'), ('#ddb073', '#c1874b'), ('#aa6234', '#84421e'),
               ('#d59158', '#ad6936'), ('#f2c07f', '#dc9f5d')]
    colors = []
    for dry, wet in palette:
        m = finish('Toasted groat', dry, .65)
        shader = m.node_tree.nodes.get('Principled BSDF')
        for f, rgb, roughness in ((dry_frame, dry, .65), (wet_frame, wet, .31)):
            for name, value in (('Base Color', linear(rgb)), ('Roughness', roughness)):
                shader.inputs[name].default_value = value
                shader.inputs[name].keyframe_insert(data_path='default_value', frame=f)
        colors.append(m)
    # Narrow chamfers on each corner, low ridge at the centre.
    shell = [(i, (i+1) % 6, 6+(i+1) % 6, 6+i) for i in range(6)]
    shell += [(6+i, 6+(i+1) % 6, 12) for i in range(6)]
    shell.append(tuple(reversed(range(6))))
    tris = np.array([(face[0], face[j-1], face[j]) for face in shell for j in range(2, len(face))])
    settled, vertices, faces, shades = [], [], [], []
    for i in range(1590):
        theta = rng.uniform(0, tau)
        r = 5.03*sqrt(rng.random())
        x, y = r*cos(theta), r*sin(theta)
        size = rng.uniform(.372, .487)
        turn = rng.uniform(0, tau)
        outline = [(size*cos(a), size*sin(a)) for a in
                   (turn+k*tau/3+offset for k in range(3) for offset in (-.134, .134))]
        floor = max(wire_height(hypot(x+u, y+v)) for u, v in outline)+.083
        cap = 4.48-.048*r*r
        if floor > cap-.38:
            continue
        coords = np.array([(x+k*u, y+k*v, h) for k, h in ((.93, 0), (1., .194))
                           for u, v in outline] + [(x+.066, y-.048, .387)])
        grain = Surface(coords, tris)
        z = grain.drop(floor, settled)
        if z > cap-.38:
            settled.pop()
            continue
        offset = len(vertices)
        vertices.extend(settled[-1].points)
        faces.extend(tuple(offset+j for j in face) for face in shell)
        c = rng.randrange(len(colors))
        shades.extend([c]*6+[min(4, c+1) if j == 2 else c for j in range(6)]+[c])
    grains = mesh('Hulled buckwheat', vertices, faces, colors[0], parent=basket)
    grains['inside'] = basket['wall']
    grains['body'] = grains.name
    for m in colors[1:]:
        grains.data.materials.append(m)
    grains.data.polygons.foreach_set('material_index', np.asarray(shades, dtype=np.int32))
    return grains
