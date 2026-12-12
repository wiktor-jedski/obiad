"""A scored French loaf, divided on the bias. Local +Z is the front cut face."""

from math import cos, radians, sin, tau

from assets.ingredients.bread import crumb, crust
from core.materials import mat
from core.primitives import sections

COUNT = 24
HALF_INCH = 1.27
BIAS = radians(24)
PITCH = HALF_INCH/cos(BIAS)
CENTRE = 2.55


def finishes(*, first=(), second=()):
    return crust(), crumb(7, first), crumb(2, second), mat('#f4bd6a')


def baguette_slice(i, materials, parent=None):
    # The centrelines of the two faces are offset: when set on edge all the
    # sections reconstruct one straight loaf rather than a stack of discs.
    rings, scars = [], []
    n = 48
    for j in range(11):
        q = min(1., max(0., (j-1)/8))
        z = HALF_INCH*(.5-q)
        axis = (i+q-COUNT/2)*PITCH
        end = max(0., (abs(axis)-14.)/(COUNT*PITCH/2-14.))
        inset = .904 if j in (0, 10) else 1
        ring = []
        for k in range(n):
            a = tau*k/n
            radius = (2.91+.057*sin(axis*.84+2*a)+.035*cos(7*a-axis*.33))*(1-.23*end**4)
            u = radius*cos(a)
            # Split the upper crust in five curved, overlapping slashes.
            along = axis+u*1.14+.078*u*u
            dist = ((along+3.16)%6.32-3.16)**2 + (u/2.42)**2
            score = max(0., 1-dist) if sin(a) > .4 else 0.
            if score > .12 and j not in (0, 10):
                scars.append(2+n*j+k)
            side = (u*inset-sin(BIAS)*z)/cos(BIAS)
            h = max(-CENTRE, .97*radius*sin(a)-score*.37)
            ring.append((side, h*inset, z))
        rings.append(ring)
    bread = sections('Baguette', rings, materials[0], parent)
    bread.data.shade_smooth()
    for material in materials[1:]:
        bread.data.materials.append(material)
    for face in bread.data.polygons[:2]:
        face.material_index = 1+face.index
        face.use_smooth = False
    for face in scars:
        bread.data.polygons[face].material_index = 3
    return bread
