"""Salt, toss, drain and firmly press grated squash on the wire screen."""

from math import cos, exp, hypot, pi, sin, sqrt

import bpy

from assets.cookware.batter_bowl import FILL, FLOOR, batter_bowl
from assets.cookware.strainer import strainer, wire_height
from assets.ingredients.courgette import shred
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.geometry import Surface
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from operations.crostini import frame_camera
from operations.dry_teaspoon import season_by_spoon
from operations.garnish import pile_top
from operations.spoon_work import stirring_spoon

# Offset the deeper bowl so the loop and the wooden grip bridge the rim.
SEAT = 3.36
PRESS = ((18, -1.42, -1.22), (48, 1.21, 1.32), (78, .35, -.53))
COUNT = 182


def _turn(i, f):
    radius = 4.12*sqrt(((i*67)%COUNT+.5)/COUNT)*(1-.69*(i/COUNT)**7)
    angle = 2.4*i+(6.6-.61*radius)*ease(f, 44+i%8, 92)
    return radius*cos(angle), radius*sin(angle), angle+pi/2+(.78 if radius < 3 else .23)*sin(i)


def _bed(i, x, y, angle, f):
    # The curled ends rise above the middle of a shred. Rest them across
    # the curved mesh rather than laying a flat disc over the bottom.
    reach = max(hypot(x+s*1.77*cos(angle), y+s*1.77*sin(angle)) for s in (-1, 1))
    bottom = max(wire_height(reach)+.07, wire_height(hypot(x, y)+.34)+.18)
    top = 5.53-.067*(x*x+y*y)
    for t, u, v in PRESS:
        load = ease(f, t-10, t)
        footprint = exp(-.19*((x-u)**2+(y-v)**2))
        top -= load*footprint*(1.12-.13*ease(f, t+3, t+8))
    return bottom+max(.06, top-bottom)*(i/(COUNT-1))


def drained_shreds(parent):
    for i in range(COUNT):
        part = shred(parent, i)
        x, y, a = _turn(i, 105)
        part.location = (x, y, _bed(i, x, y, a, 105))
        part.rotation_euler.z = a
        yield part


def screen():
    return strainer(finish('Satin stainless', '#bdd4da', .31, .44))


def _station():
    receiver = batter_bowl()
    receiver.location.x = 1.05
    basket = screen()
    basket.location.z = SEAT
    return basket, receiver


def toss(view):
    basket, _ = _station()
    for i in range(COUNT):
        part = shred(basket, i)
        for f in range(43, 95, 2):
            x, y, a = _turn(i, f)
            z = _bed(i, x, y, a, 1)
            key(part, f, (x, y, z), (0, 0, a))
    powder = group('Salt over sieve')
    powder['wall'] = basket['wall']
    bpy.context.scene.frame_set(1)
    graph = bpy.context.evaluated_depsgraph_get()
    support = [Surface.evaluated(p, graph) for p in basket.children if p.name.startswith('Grated zucchini')]
    # Keep the three columns of salt in their release order. The spoon
    # first turns toward the cook and ends with its lip facing away.
    targets = [(x, y, pile_top(support, x, y)[0].z+.17)
               for y in (-2.96, -1.72, -.51, .65) for x in (-1.14, 0, 1.14)]
    season_by_spoon(powder, targets, 21, dissolve=38)
    spoon = stirring_spoon(44, 91, height=SEAT+4.21, path=(2.88, 2.66), turns=1.64)
    carrier = group('Reach around salt measure')
    spoon.parent = carrier
    key(carrier, 28, (-26, 0, 4))
    key(carrier, 43, (0, 0, 0))
    camera((3.1, 0, 7.72), 36 if view == 'main' else 38, 42 if view == 'main' else 59, 5)


def _liquid(receiver, lift, *, pressing):
    fluid = finish('Zucchini juice', '#b6d84e', .21)
    plane = horizontal_cut('Vegetable juice', FILL, fluid, receiver)

    def level(f):
        if pressing:
            return 1.21+.182*sum(ease(f, t-4, t+15) for t, _, _ in PRESS)
        return FLOOR+.63*ease(f, 5, 85)

    for f in FRAMES:
        set_level(plane, f, level(f))
    for i in range(45):
        t, x, y = PRESS[i//15]
        start = t-6+i%15 if pressing else 2+2*i
        x = .8*cos(i*2.4)+x
        y = .8*sin(i*2.4)+y
        z = SEAT+lift(start)+wire_height(hypot(x, y))
        drop = liquid(ball('Expressed juice', (x, y, z), (.146, .146, .32), fluid))
        for dt in range(8):
            u = dt/7
            key(drop, start+dt, (x, y, z+(level(start+dt)-z)*u*u))
            scale_at(drop, start+dt, (sin(pi*u)**.43,)*3)


def drain(view):
    basket, receiver = _station()
    for i in range(COUNT):
        x, y, a = _turn(i, 105)
        part = shred(basket, i, (x, y, _bed(i, x, y, a, 1)))
        part.rotation_euler.z = a

    def lift(f):
        return 7.26*(1-ease(f, 25, 55)+ease(f, 79, 99))

    _liquid(receiver, lift, pressing=False)
    cam = camera((0, 0, 0), 40)
    for f in FRAMES:
        key(basket, f, (0, 0, SEAT+lift(f)))
        look = ease(f, 76, 104)
        frame_camera(cam, f, (3, 0, 7.95), 35+6*look, (16 if view == 'main' else 32)+28*look, 8)


def press(view):
    basket, receiver = _station()

    def lift(f):
        return 7.26*(1-ease(f, 1, 9)+ease(f, 87, 100))

    _liquid(receiver, lift, pressing=True)
    curls = []
    for i in range(COUNT):
        x, y, a = _turn(i, 105)
        part = shred(basket, i)
        curls.append(part)
        part.rotation_euler.z = a
        for t, _, _ in PRESS:
            for f in (t-10, t, t+3, t+8):
                key(part, f, (x, y, _bed(i, x, y, a, f)))
    tool = tablespoon()
    spoon = next(o for o in tool.children if o.name == 'Spoon bowl')
    tool.rotation_euler = (0, -.07, .83)
    contacts = []
    for t, x, y in PRESS:
        # Seat the outside of the actual spoon on the highest curls below
        # its oval footprint. An average height lets tips pierce the cup.
        tool.location = (x, y, 0)
        for f in (t-10, t):
            bpy.context.scene.frame_set(f)
            graph = bpy.context.evaluated_depsgraph_get()
            food = [Surface.evaluated(part, graph) for part in curls]
            seat = Surface.evaluated(spoon, graph).drop(SEAT, food)+lift(f)
            if f < t:
                contacts.extend(((f-4, (x, y, seat+4.12)), (f, (x, y, seat))))
            else:
                contacts.extend(((f, (x, y, seat)), (f+3, (x, y, seat)), (f+9, (x, y, seat+4.12))))
    for f, pos in contacts:
        key(tool, f, pos)
    key(tool, 1, (-6, 18, 30))
    key(tool, 97, (2, 22, 24))
    cam = camera((0, 0, 0), 40)
    for f in FRAMES:
        key(basket, f, (0, 0, SEAT+lift(f)))
        look = lift(f)/7.26
        frame_camera(cam, f, (3, 1.25, 9.1), 42+5*look, (43 if view == 'main' else 54)-22*look, 4)
