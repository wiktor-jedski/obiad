"""Rub a two-tablespoon pat from the middle out to the sloping pastry rim."""

from math import cos, sin, sqrt, tau

from assets.cookware.pie_tin import FLOOR, RADIUS, pie_tin
from assets.ingredients.butter import pat
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, mesh, tube
from core.timing import FRAMES
from effects.liquids import liquid


def buttered_tin(*, animate=False):
    pan = pie_tin()
    film = translucent('Butter smear', '#ffdd65', .72)
    film.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .18
    base = liquid(cyl('Buttered base', (0, 0, FLOOR+.035), RADIUS, .068, film, .03, pan, n=96))
    steps = 160
    path, strip, faces = [], [], []
    for i in range(steps+1):
        a = i*tau/steps
        for r, z in ((10.39, .382), (10.66, .55), (11.72, 3.43+.19*sin(7*a))):
            strip.append((r*cos(a), r*sin(a), z))
        if i:
            for k in (3*i-3, 3*i-2):
                faces.append((k, k+1, k+4, k+3))
    wall = liquid(mesh('Buttered wall', strip, faces, film, parent=pan, smooth=True))
    for i in range(steps+1):
        a, r = 2.85*tau*i/steps, 9.91*sqrt(i/steps)
        path.append((r*cos(a), r*sin(a), FLOOR+.086))
    track = liquid(tube('Butter trail', path, .061, '#fff0ae', pan))
    if animate:
        build = wall.modifiers.new('Spread up sides', 'BUILD')
        build.frame_start, build.frame_duration = 65, 33
        butter = pat(pan, (0, 0, 0), (3.9, 4.12, 1.89))
        for f in FRAMES:
            spread = ease(f, 9, 65)
            side = ease(f, 57, 65)
            rim = min(1., max(0., (f-65)/33))
            a = 3*tau*spread+rim*tau
            # Follow the wall outward as the last of the pat wears away.
            r = 8.29*sqrt(spread)+side*(2.52+.32*rim+.09*rim**4)
            remaining = 1-.64*spread-.36*rim
            thick = remaining**.66
            h = FLOOR+.94*thick+.08*spread+5.9*(1-ease(f, 1, 9))+1.64*side
            key(butter, f, (r*cos(a), r*sin(a), h), (0, -1.21*side, a))
            scale_at(butter, f, (remaining**.14, remaining**.2, thick))
            scale_at(base, f, (sqrt(spread), sqrt(spread), 1))
            track.data.bevel_factor_end = spread
            track.data.keyframe_insert('bevel_factor_end', frame=f)
    return pan


def grease(view):
    buttered_tin(animate=True)
    camera((0, 0, 2.3), 41, 47 if view == 'main' else 64, 8)
