"""Tip the open tin over a wire strainer and let the last of the packing liquid drain."""

from math import atan, cos, pi, sin, tau

import bpy
from mathutils import Matrix, Vector

from assets.containers.tin import SMALL_INSIDE
from assets.cookware.strainer import strainer, wire_height
from assets.ingredients.chickpea import BEANS, HEIGHT, chickpea, chickpea_tin
from core.camera import camera
from core.materials import finish, translucent
from core.motion import ease, key
from core.primitives import lathe
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import horizontal_cut, set_level
from effects.rigid_food import bake_contacts
from operations.crostini import frame_camera
from operations.pour import flow, tip_angles


def _charge(origin):
    charge = []
    for i in range(BEANS):
        layer, column = divmod(i, 14)
        n, r = (4, .94) if column < 4 else (10, 2.45)
        a = tau*column/n+.25*layer
        bean = chickpea(i)
        bean.location = origin+Vector((r*cos(a), r*sin(a), .28+HEIGHT/2+layer*1.25))
        bean.rotation_euler.z = a
        charge.append(bean)
    return charge


def drain_chickpeas(view):
    basket = strainer(finish('Satin stainless', '#bdd4da', .31, .44))
    basket.rotation_euler.z = .18
    can = chickpea_tin()
    r, h = SMALL_INSIDE[-1]
    brine = translucent('Chickpea brine', '#ecc177', .56)
    plane = horizontal_cut('Packing liquid', [(0, .22), *SMALL_INSIDE, (0, h)], brine, can)
    contact = atan((h-7.9)/r)
    angles = tip_angles([(r, .22-h), (r, 0)], 19, 51, contact)
    for frame in range(19, 51):
        angles[frame+.5] = .5*(angles[frame]+angles[frame+1])

    def lip(f):
        return Vector((-3.05-3.54*(1-ease(f, 1, 19))-20*ease(f, 79, 100), 0,
                       14.5-6.46*ease(f, 24, 50)+6.46*ease(f, 79, 100)))

    def pose(f):
        up = ease(f, 1, 19)
        leave = ease(f, 78, 100)
        angle = angles.get(f, contact*up if f < 19 else pi/2+.63*ease(f, 51, 65)-1.9*leave)
        turn = Matrix.Rotation(angle, 4, 'Y')
        turn.translation = lip(f)-turn @ Vector((r, 0, h))
        return turn

    charge = _charge(pose(1).translation)
    # The wire gauge is much smaller than a pulse; bake against the smooth
    # envelope, then measure the result against the full interwoven screen.
    screen = lathe('Wire envelope', [(i*.285, wire_height(i*.285)+.062) for i in range(21)],
                   '#bdd4da', n=48)
    bpy.context.view_layer.update()
    bake_contacts(charge, [(bpy.data.objects['Can wall'], pose), (screen, None)], release=1)
    bpy.data.batch_remove(ids=[screen, screen.data])
    for bean in charge:
        bean['inside'] = basket['wall']
    cam = camera((0, 0, 6), 41)
    for f in FRAMES:
        transform = pose(f)
        key(can, f, transform.translation, transform.to_euler('XYZ', can.rotation_euler))
        head = r*sin(contact-contact*ease(f, 1, 19))/cos(contact) if f < 19 else 0
        z = (transform @ Vector((r, 0, h))).z-head
        set_level(plane, f, z if f < 51 else -2)
        close = ease(f, 75, 99)
        frame_camera(cam, f, (-.55+2.42*close, 0, 7.72-6.16*close), 43-12.5*close,
                     (29 if view == 'main' else 41)+7*close)
    flow('Brine stream', brine, lip, 2.56, lambda f: .16+3.1*ease(f, 39, 68), .83,
         angles, 5, ripples=False)
    for j in range(5):
        x = (j-2)*.97
        track = {f: (x, 0, wire_height(abs(x))+.09) for f in FRAMES}
        runoff(track, 25+j, 88+3*j)
