"""Reduce a firm cheese block against the coarse teeth, then lift away the shell."""

from math import cos
from random import Random

from assets.ingredients.mozzarella import block, shreds
from assets.utensils.box_grater import box_grater
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.materials import finish, mat
from core.motion import ease, hidden_at, key
from operations.crostini import frame_camera
from operations.grate import stroke


def grated(parent, *, yellow=False):
    rng = Random(53)
    pile = []
    for layer in range(6):
        for col in range(7):
            for row in range(4):
                x = (row-1.5)*(2.06-.058*layer)+rng.uniform(-.24, .24)
                y = (col-3)*(.72-.023*layer)+rng.uniform(-.11, .11)
                z = layer*(.42-.008*x*x-.011*y*y)
                pile.append(((x, y, z), rng.uniform(-.83, .83)))
    for i, (loc, yaw) in enumerate(pile):
        pair = shreds(parent, i)
        if yellow:
            for strand in pair.children:
                slot = strand.material_slots[0]
                slot.link = 'OBJECT'
                slot.material = mat('#ffcc54' if strand.location.y < 0 else '#ffe28b')
        pair.location = loc
        pair.rotation_euler.z = yaw
        yield pair


def grate_mozzarella(view, *, yellow=False):
    board = transfer_board()
    board.location.x = -7.35
    grater = box_grater()
    cheese, cut = block()
    progress = stroke(cheese, grater, 3, 79, cycles=5, top=13.7)
    for f, fraction in progress:
        cut.value = fraction
        cut.keyframe_insert('value', frame=f)
    for obj in cheese.children:
        if yellow:
            obj.name = 'Yellow cheese'
            obj.active_material = finish('Golden curd', '#ffce55', .36)
        hidden_at(obj, 78, False)
        hidden_at(obj, 79, True)
    # The hollow body fills from the base up, in bursts on the downstrokes only.
    pile = list(grated(None, yellow=yellow))
    for i, pair in enumerate(pile):
        f = next(f for f, fraction in progress if fraction*len(pile) > i)
        x, y, z = pair.location
        yaw = pair.rotation_euler.z
        phase = 9*(f-3)/76
        height = 13.7-8.7*ease(phase%2, 0, 1)
        for obj in pair.children:
            hidden_at(obj, f-1, True)
            hidden_at(obj, f, False)
        for dt in range(9):
            t = dt/8
            key(pair, f+dt, (.58*x+.42*x*t, -2.04+(y+2.04)*t,
                             z+(height-z)*(1-t*t)), (0, .28*cos(i)*(1-t), yaw*t))
    for f in range(87, 106):
        lift = ease(f, 87, 96)
        back = ease(f, 94, 105)
        key(grater, f, (-13.6*back, 1.4*back, 4.1*lift-2*back))
    cam = camera((0, 0, 10), 46)
    for f in range(77, 106):
        widen = ease(f, 77, 97)
        frame_camera(cam, f, (-2-2*widen, -.8, 10.1+2.7*widen), 46+12*widen,
                     22 if view == 'main' else 38, 29)
