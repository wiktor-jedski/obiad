"""Surface ripples, simmering bubbles and dissolving cream ribbons."""

from math import cos, pi, sin, tau

from core.motion import ease, hidden_at, key, scale_at
from core.primitives import arc, ball, group, mesh, tube
from core.timing import FRAMES, LAST
from effects.liquids import liquid


def ripple(parent, xy, frame, radius, length=13):
    ring = liquid(tube('Ripple', arc(1, 0, tau, .032, 48), .05, '#fff0bd', parent))
    ring.location.x, ring.location.y = xy
    for f in range(frame, frame+length+1):
        u = (f-frame)/length
        r = radius*(.15+.85*u)
        scale_at(ring, f, (r, r, 1) if 0 < u < 1 else (0, 0, 0))
        ring.data.bevel_depth = .09*(1-u)
        ring.data.keyframe_insert(data_path='bevel_depth', frame=f)


def simmer(surface, gentle):
    # Separate small bubbles burst near the edge. Never cover the pot in boiling foam.
    sites = [(-6.3, .42), (3.17, 3.32), (3.17, -4.92), (-2.09, 4.65), (-4.2, -.93), (5.38, 1.5)]
    for f in FRAMES:
        key(surface, f, rot=(0, 0, (.071 if gentle else .13)*sin(tau*(f-1)/(LAST-1))))
    for i, site in enumerate(sites):
        x, y = site
        radius = (.51 if gentle else .67) + .05*(i%3)
        root = liquid(group('Simmer', (x, y, 0), surface))
        ball('Bubble', (0, 0, -.07), (radius, radius, radius*.86), '#ffda91' if gentle else '#efb975', root)
        tube('Bubble highlight', arc(radius*.69, 1.97, 3.69, radius*.5, 10), .061, '#fffad5', root)
        period = 54 if gentle else 32
        for f0 in range((24 if gentle else 4)+i*(8 if gentle else 5), 99, period):
            for k, size in [(0, 0), (5, .61), (9, 1), (10, 0)]:
                scale_at(root, f0+k, (size,)*3)
            ripple(surface, site, f0+8, radius*1.98, 9)


def swirl(surface, index):
    # A tapered strand stretches from the pool into the moving stock and dissolves.
    n = 60
    def ribbon(f):
        size = ease(f, 23+index*5, 40+index*6)*(1-ease(f, 58+index*4, 87+index*4))
        twist = ease(f, 32, 90)
        for i in range(n+1):
            u = i/n
            a = pi+.19+index*.17 + (u-.5)*(.87+twist*(5.2+index))
            r = 2.49 + twist*((u-.5)*3.1 + (index-1)*1.21)
            half = size*(1.07 if not index else .36)*sin(pi*u)**.58
            for sign in (-1, 1):
                yield ((r+sign*half)*cos(a), (r+sign*half)*sin(a), .017+.008*index)
    obj = liquid(mesh('Cream swirl', list(ribbon(48)), [(i, i+1, i+3, i+2) for i in range(0, 2*n, 2)],
                      ('#fff4d8', '#ffecce', '#ffe4b9')[index], parent=surface))
    obj.visible_shadow = False
    obj.shape_key_add(name='Ribbon')
    for f in range(21, 101, 2):
        shape = obj.shape_key_add(name=f'Dissolve {f}')
        for v, point in zip(shape.data, ribbon(f)):
            v.co = point
        for k, w in ((f-2, 0), (f, 1), (f+2, 0)):
            shape.value = w
            shape.keyframe_insert(data_path='value', frame=k)
    for f, hide in ((1, True), (23, False), (96, True)):
        hidden_at(obj, f, hide)
