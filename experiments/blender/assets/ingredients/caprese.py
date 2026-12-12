"""Cross sections for fresh plum tomatoes and hand-formed mozzarella."""

from math import cos, sin, sqrt, tau

import bpy

from core.materials import finish, mat
from core.primitives import ball, group, mesh, sections

QUARTER_INCH = .635
ROUNDS = 8


def _pulp(root, r, angle):
    """Three lobes of gel and the seed pairs on a single cut face."""
    points, faces = [], []
    for i in range(3):
        a = angle+i*tau/3
        for j in range(5):
            start = len(points)
            if not j:
                outline = [(.51+.23*cos(t), .53*sin(t)) for t in (tau*k/24 for k in range(24))]
            else:
                s = j*.183-.46
                outline = [(.52+.087*cos(t), s+.048*sin(t)) for t in (tau*k/10 for k in range(10))]
            for x, z in outline:
                x -= z*z*.41
                points.append((r*(x*cos(a)-z*sin(a)), -QUARTER_INCH/2+.003-.001*j,
                               r*(x*sin(a)+z*cos(a))))
            faces.append(range(start, len(points)))
    pulp = mesh('Roma seed pockets', points, faces, '#c52312', parent=root)
    pulp.data.materials.append(mat('#ffcf76'))
    for poly in pulp.data.polygons:
        poly.material_index = int(poly.index % 5 != 0)


def round_slice(index, *, cheese, batch=0):
    """Local -Y is the exposed cut, Z=0 the centre of the intact ball."""
    name = 'Fresh mozzarella' if cheese else 'Roma tomato'
    root = group(name)
    radius = 3.08 if cheese else 2.43
    phase = batch*1.72
    rings = []
    for i in range(7):
        y = (i/6-.5)*(QUARTER_INCH-.01)
        u = (index-3.5+y/QUARTER_INCH)/4
        # Gently fluted shoulders and flatter ends on the trimmed plum fruit.
        if index < 0:
            y -= .28*(1-i/6)
            ratio = sqrt(.32 if cheese else .44*.945**2)*sqrt(1-.963*(1-i/6)**2)
        else:
            ratio = sqrt(1-.68*u*u) if cheese else sqrt(1-.56*u**4)*(1+.055*u)
        r = radius*ratio
        if i == 0:
            front = r
        ring = []
        for k in range(40):
            a = tau*k/40
            ripple = .021*sin(3*a+phase)+.014*cos(5*a+2*u)+.009*sin(8*a+u+phase)
            ring.append((r*(1+ripple)*cos(a), y, r*(1+ripple)*sin(a)))
        rings.append(ring)
    outer = bpy.data.materials.get(name) or finish(name, '#fff3d4' if cheese else '#dc3218', .32 if cheese else .26)
    fruit = sections('Mozzarella curd' if cheese else 'Roma skin', rings, outer, root)
    fruit.data.shade_smooth()
    fruit.data.materials.append(mat('#fffbed' if cheese else '#ff6643'))
    for cap in fruit.data.polygons[:2]:
        cap.material_index = 1
        cap.use_smooth = False
    if index < 0:
        fruit.data.polygons[0].material_index = 0
        if not cheese:
            ball('Stem scar', (0, -.593, 0), (.28, .045, .28), '#a4a540', root)
    elif not cheese:
        _pulp(root, front, phase+.24*index)
    return root
