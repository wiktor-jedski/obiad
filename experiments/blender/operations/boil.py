"""Clear boiling water, lifting inserts and runoff from drained food."""

from math import cos, sin

from mathutils import Vector

from assets.appliances.hob import Heat, hob
from assets.cookware.basket import basket
from assets.cookware.pot import POT_R, pot
from assets.ingredients.potato import potato
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES
from effects.boil import rolling_boil
from effects.leaf_water import runoff
from effects.liquids import liquid
from effects.steam import steam


def water_surface(pan, level, *, start, stop, covered=False):
    """Follow displacement with a translucent water column and a moving meniscus."""
    water = translucent('Cooking water', WATER, .32)
    floor = pan['floor']+.03
    column = liquid(cyl('Boiling water', (0, 0, 0), POT_R-.04, 1, water, parent=pan, n=96))
    top = group('Water line', parent=pan)
    for r, a in ((8.2, 1.77), (7.94, 2.54), (8.12, 4.96)):
        liquid(tube('Water glint', arc(r, a, a+.53, .018), .066, '#d7f5ff', top))
    for f in FRAMES:
        z = level(f)
        key(column, f, (0, 0, (z+floor)/2))
        scale_at(column, f, (1, 1, z-floor))
        key(top, f, (0, 0, z))
    rolling_boil(top, start, stop, color='#8cd2e2')
    if covered:
        return top
    for i, x in enumerate((-4.72, .6, 4.83)):
        strip = steam(top, x, 5.03, .15, 5.04+.48*i, i*2.7)
        if start > 0:
            scale_at(strip, max(1, start-7), (0,)*3)
            scale_at(strip, start+19, (1,)*3)
    return top


def boil_potatoes(view, *, peeled):
    pan = pot(0)
    hob(pan, Heat.MEDIUM)
    insert = basket()
    for x in (-4.86, 0, 4.86):
        for y in (-3.33, 3.33):
            tuber = potato((x, y, 0), peeled=peeled, parent=insert)
            tuber['body'] = tuber.name
            tuber['inside'] = pan['wall']
    # Water displaced by the six potatoes returns to the pot as they clear it.
    water_surface(pan, lambda f: 5.88-1.86*ease(f, 51, 72), start=4, stop=47)
    track = {}
    for f in FRAMES:
        lift = ease(f, 50, 84)
        z = .96+9.91*lift
        track[f] = z
        key(insert, f, (0, 0, z))
    for i in range(7):
        a = i*2.4
        path = {f: (6.1*cos(a), 6.1*sin(a), z-.21) for f, z in track.items()}
        runoff(path, 70+i, 91+2*i)
    cam = camera((0, 0, 3.42), 41, 58 if view == 'main' else 74, 6)
    key(cam, 47, cam.location, cam.rotation_euler)
    # Move down toward the rim to make the separation and draining water legible.
    if view == 'main':
        d = Vector((.096, -.849, .52)).normalized()
        key(cam, 86, Vector((0, 0, 8.82))+123*d, (-d).to_track_quat('-Z', 'Y').to_euler())
