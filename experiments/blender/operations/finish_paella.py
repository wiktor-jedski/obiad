"""Return the reserved shellfish, check the rice, then rest and serve from the pan."""

from math import cos, pi, sin, tau

import numpy as np

from assets.cookware.dipping_dish import dipping_dish
from assets.cookware.trivet import trivet
from assets.ingredients.crustaceans import langoustine
from assets.ingredients.mussel import HEIGHT, OPEN, mussel
from assets.ingredients.rice import rice_surface
from assets.utensils.spoons import tasting_spoon
from assets.utensils.tablespoon import tablespoon
from assets.utensils.tea_towel import U, V, tea_towel
from core.camera import camera
from core.materials import mat
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.steam import steam
from operations.crostini import frame_camera
from operations.pastry import shape_poses
from operations.saffron_stock import ABSORBED, levels, simmer_pan
from operations.sofrito import GOLD


def _return_shells(pan, step):
    # The inward-facing tail fans leave a small well at the centre for tasting.
    for i in range(19):
        if i < 8:
            item = langoustine()
            a = i*tau/8
            r, height = 11.35, 0
        else:
            item, _ = mussel(angle=OPEN, cooked=True)
            a = (i+.5)*tau/8
            r, height = 16.49 if i < 16 else 9.56, HEIGHT
        item.parent = pan
        item['body'] = item.name
        item['inside'] = pan['wall']
        for f in FRAMES if step != 22 else (1,):
            place = ease(f, 1+i*2, 14+i*2) if step == 20 else 1
            z = ABSORBED+height
            key(item, f, (r*cos(a), r*sin(a), z+(81-z)*(1-place)), (0, 0, a))


def _sample(parent, *, tasting=True, toasted=False):
    root = group('Sample of rice', parent=parent)
    root['role'] = 'soft'
    r = 1.45 if tasting else 1.57
    height = .54 if tasting else 1.09
    ball('Spoonful of paella', (0, 0, -.06), (r, r, height), '#fca420', root)

    def level(x):
        return height*(1-(x/r)**2)**.5-.06

    grains = rice_surface(root, r-.09, 28, level)
    grains.name = 'Carried grains'
    for i, color in enumerate(GOLD):
        grains.data.materials[i] = mat(color)
    if toasted:
        ball('Toasted underside', (0, 0, -.42), (1.39, 1.24, .26), '#aa4b14', root)
    if not tasting:
        root.scale.x = 1.45
    return root


def _taste_rice(step, first, *, toasted=False):
    spoon = tasting_spoon()
    sample = _sample(spoon, toasted=toasted)
    # Use a fresh spoon for every check. It leaves to the near side after pickup.
    for f in range(first-9, first+26):
        arrive = 1-ease(f, first-9, first)
        dip = ease(f, first, first+7)
        lift = ease(f, first+10, first+19)
        leave = ease(f, first+19, first+25)
        h = levels(step, f)[0]
        lane = 17 if first == 80 else -17
        key(spoon, f, (.85-.99*dip+4*lift+lane*(arrive+leave), 53*arrive-59*leave,
                       h+.09+8.37*(1-dip)+10.65*lift), (0, -.21*(dip-lift), .38))
        scale_at(sample, f, (ease(f, first+6, first+10),)*3)


def check_rice(view):
    pan, _ = simmer_pan(20)
    _return_shells(pan, 20)
    _taste_rice(20, 50)
    _taste_rice(20, 80)
    cam = camera((0, 0, 0), 68)
    for f in FRAMES:
        close = ease(f, 45, 59)
        frame_camera(cam, f, (2.72, 0, 4.12), (68 if view == 'main' else 77)-5*close,
                     42 if view == 'main' else 58)


def finish_rice(view):
    pan, _ = simmer_pan(21)
    _return_shells(pan, 21)
    _taste_rice(21, 71, toasted=True)
    cam = camera((0, 0, 0), 67)
    for f in FRAMES:
        close = ease(f, 35, 71)-ease(f, 90, 105)
        frame_camera(cam, f, (0, 0, 3.74+1.22*close), (68 if view == 'main' else 75)-21*close,
                     42 if view == 'main' else 60)


def _rest_towel(center):
    x, y = 26.4*U, 25.6*V
    r = np.hypot(x, y)
    ripple = .17*np.sin(21*U+4*V)+.13*np.cos(18*V-2*U)
    loops = np.clip((abs(x)-21)/4, 0, 1)*np.clip((10-abs(y))*.25, 0, 1)
    fall = np.clip((r-22.8)*.72, 0, 5.2)*(1-loops)
    gather = 1-.013*fall
    shell_clearance = (ABSORBED-2.21)*np.clip((22.2-r)/3, 0, 1)
    seat = 6.12+.18*np.cos(.27*r)-fall+1.23*loops+shell_clearance

    def pose(f):
        draw = ease(f, 33, 54)-ease(f, 68, 84)
        lower = ease(f, 43, 58)-ease(f, 63, 76)
        z = 14.88*(1-lower)+seat*lower+ripple+.78*(1-lower)*np.sin(16*V)
        return np.dstack((center+x*gather, 49*(1-draw)+y*gather, z))

    cloth = tea_towel(pose(33))
    cloth.data.materials[0] = mat('#fffdfa')
    cloth.data.materials[1] = mat('#c4d5dc')
    cloth.data.materials[2] = mat('#eef2f5')
    shape_poses(cloth, range(33, 85), pose, 'Cover')
    key(cloth, 1, (0, 30, 0))
    key(cloth, 32, (0, 0, 0))
    key(cloth, 84, (0, 0, 0))
    key(cloth, 96, (0, 30, 0))


def _serve(center):
    dish = dipping_dish(center+46)
    key(dish, 76, (center+68, 0, 0))
    key(dish, 94, (center+46, 0, 0))
    spoon = tablespoon()
    load = _sample(None, tasting=False)
    for f in range(68, 106):
        arrive = 1-ease(f, 68, 77)
        dip = ease(f, 77, 82)
        lift = ease(f, 83, 89)
        travel = ease(f, 88, 98)
        release = ease(f, 97, 103)
        angle = pi*.75*release
        pos = (center+46*travel, -74*arrive, ABSORBED+.38+10*(1-dip+lift)-5*travel)
        rot = angle, -.39*(dip-lift), 0
        key(spoon, f, pos, rot)
        if f <= 101:
            key(load, f, pos, rot)
            amount = ease(f, 81, 84)
            scale_at(load, f, (1.45*amount, amount, amount))
        else:
            # Slide over the near lip first, then settle onto the shallow dish.
            fall = (f-101)/4
            roll = 1-ease(f, 102, 105)
            key(load, f, (center+46, -2.27*(1-(1-fall)**3), pos[2]-6.299*fall**2),
                (angle*roll, 0, 0))
    vapour = steam(dish, -.12, .43, 2.44, 5.36, .12)
    scale_at(vapour, 101, (0,)*3)
    scale_at(vapour, 105, (1,)*3)


def rest_and_serve(view):
    pan, _ = simmer_pan(22)
    _return_shells(pan, 22)
    center = 41
    trivet(center)
    _rest_towel(center)
    _serve(center)
    cam = camera((0, 0, 0), 96)
    for f in FRAMES:
        move = ease(f, 4, 27)
        lift = ease(f, 1, 8)-ease(f, 26, 32)
        key(pan, f, (center*move, 0, 4*lift))
        follow = ease(f, 9, 35)
        serve = ease(f, 82, 98)
        frame_camera(cam, f, (15+(center-15)*follow+17.5*serve, 0, 5.1),
                     96-14*follow+13*serve, 39 if view == 'main' else 51)
