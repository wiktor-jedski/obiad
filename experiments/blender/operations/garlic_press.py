"""Press peeled cloves into a prep dish or directly over a frying pan."""

from math import atan, sin

from assets.cookware.dipping_dish import FLOOR, dipping_dish
from assets.ingredients.garlic import clove, crushed
from assets.utensils.garlic_press import DIE, PIVOT, garlic_press
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import cyl
from core.timing import LAST


def _charge(press, start, span, load):
    charge = clove(press)
    charge['role'] = 'soft'
    hidden_at(charge, start-1, True)
    hidden_at(charge, start, False)
    if load:
        key(charge, start, (0, -6.2, 3.35))
        key(charge, start+.2*span, (0, 0, 3.35))
    key(charge, start+.31*span, (0, 0, .3))
    for t, thickness in ((.42, 1), (.7, .05)):
        scale_at(charge, start+t*span, (1, 1, thickness))
    hidden_at(charge, start+.70*span, True)


def _extrude(press, start, span, drop):
    for i, (x, y) in enumerate(DIE):
        if x*x+y*y > 1.4:
            continue
        strand = cyl('Garlic strands', (x, y, 0), .154, 1, '#ffe6ad', .09, press, n=10)
        strand['role'] = 'soft'
        length = 1.43+.4*sin(i*3.71)
        for phase, size, offset in ((.43, 0, 0), (.66, length, 0), (.73, length, .22*drop), (.86, 0, drop)):
            frame = start+span*(phase+.02*(i % 5))
            width = min(1., size*3)
            scale_at(strand, frame, (width, width, size))
            key(strand, frame, (x, y, -offset-size/2))


def squeeze(target, start, end, cloves=2, *, load=False):
    """Leave the crushed pulp at target. Load in view only for the close-up."""
    x, y, z = target
    press, arm, piston = garlic_press()
    pile = crushed(target, cloves)
    height = 4.65 if load else 8.5
    margin = 0 if load else (end-start)*.19
    span = (end-start-2*margin)/cloves
    for i in range(cloves):
        at = start+margin+i*span
        _charge(press, at, span, load)
        _extrude(press, at, span, height-i*.34)
        opening = 4.97 if load else 2.45
        for t, gap in ((0, opening), (.3, opening), (.42, 1.94), (.7, .37), (.83, .37),
                       (1, opening if i+1 < cloves else .83)):
            frame = at+t*span
            key(arm, frame, rot=(0, -atan((gap-.37)/-PIVOT[0]), 0))
            key(piston, frame, (0, 0, gap))
        for t, amount in ((.82, i/cloves), (.96, (i+1)/cloves)):
            scale_at(pile, at+t*span, (amount**.35, amount**.35, amount**.72))
    if load:
        key(press, start, (x, y, z+height))
        key(press, end, (x, y, z+height))
        key(press, LAST, (x+4, y+1, z+height+1.6))
    else:
        for frame, dz in ((start, 46), (start+margin, 0), (end-margin, 0), (end, 46)):
            key(press, frame, (x, y, z+height+dz))
    return pile


def press_into_dish(view, *, cloves=2):
    dish = dipping_dish()
    pile = squeeze((0, 0, FLOOR), 1, 92, cloves, load=True)
    pile['inside'] = dish['wall']
    cam = camera((5.6, 0, 10.1), 42, 23 if view == 'main' else 53, 12)
    home = cam.location.copy()
    for f in (1, 84, LAST):
        focus = ease(f, 84, LAST)
        key(cam, f, (home.x-focus, home.y, home.z-5.8*focus))
        cam.data.ortho_scale = 42-10*focus
        cam.data.keyframe_insert('ortho_scale', frame=f)
