"""Cooked kabuli chickpeas with a pinched beak and a cleft between lobes."""

from math import cos, sin, tau

from assets.containers.tin import tin
from core.materials import finish
from core.primitives import sections

HEIGHT = 1.16
BEANS = 84


def chickpea_tin():
    can = tin('#cd772e', small=True)
    # Solid paper and ink sleeves leave a genuine hollow bore for the beans.
    for label in can.children:
        if label.name.startswith(('Paper wrap', 'Printed band')):
            sleeve = label.modifiers.new('Paper thickness', 'SOLIDIFY')
            sleeve.thickness = .009
            sleeve.offset = 0
    return can


def chickpea(index, parent=None):
    profile = ((-.58, .2, 0), (-.46, .74, 0), (-.18, 1, 0), (.19, .99, .02),
               (.42, .78, .07), (.54, .38, .13), (.58, .14, .21))
    rings = []
    for z, r, dx in profile:
        ring = []
        for k in range(12):
            a = tau*k/12
            lobe = .87 if k in (0, 6) else 1+.038*sin(3*a+index)
            ring.append((dx+r*.61*cos(a)*lobe, r*.56*sin(a), z))
        rings.append(ring)
    tone = ('#efbc68', '#ffce79', '#ffda91', '#edb75a')[index%4]
    bean = sections('Chickpea', rings, finish('Cooked pulse', tone, .31), parent)
    bean.data.shade_smooth()
    return bean
