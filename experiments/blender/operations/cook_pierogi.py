"""Follow three crescents from the simmer to the first serving."""

from math import cos, sin, tau

from assets.appliances.hob import Heat, hob
from assets.cookware.plate import FLOOR, plate
from assets.cookware.pot import pot
from assets.ingredients.pierogi import pierogi
from assets.utensils.skimmer import skimmer
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.simmer import ripple
from effects.steam import steam
from operations.boil import water_surface
from operations.spoon_work import stirring_spoon

WATERLINE = 5.21
FLOAT = 4.52


def _position(i, angle=0.):
    a = tau*i/3+angle
    return (5.52*sin(a), -5.52*cos(a)), (0, 0, a)


def _crescent(pan, cooked):
    piece = pierogi('Pieróg', cooked=cooked)
    piece['inside'] = pan['wall']
    return piece


def drop_pierogi(view):
    pan = pot(0)
    hob(pan, Heat.MEDIUM)
    surface = water_surface(pan, lambda f: 4.86+.35*ease(f, 9, 43), start=0, stop=103)
    for i, start in enumerate((30, 2, 16)):
        piece = _crescent(pan, False)
        for f in FRAMES:
            t = ease(f, start, start+16)
            turn = ease(f, 53, 100)
            xy, rotation = _position(i, (turn-1)*tau/3)
            if f == start+8:
                ripple(surface, xy, f, 2.4, 17)
            z = 12.35-11.78*t+(.97+.28*sin(.24*f+i))*sin(turn*tau/2)
            key(piece, f, (*xy, z), rotation)
    stirring_spoon(51, 96, height=3.35, path=(1.74, 1.65), retreat=(9.08, 7.3))
    camera((0, -.5, 6.55), 39, 56 if view == 'main' else 72, -7)


def simmer_pierogi(view):
    pan = pot(0)
    hob(pan, Heat.TO_LOW)
    top = water_surface(pan, lambda _: WATERLINE, start=0, stop=35)
    for i in range(3):
        piece = _crescent(pan, True)
        for f in FRAMES:
            t = ease(f, 9+i*11, 51+i*11)
            xy, rotation = _position(i, .15*sin(f*.084)*t)
            key(piece, f, (*xy, .57+(FLOAT-.57+.18*sin(f*.27+i))*t), rotation)
        for first in (46, 77):
            ripple(top, _position(i)[0], first+i*5, 2.54, 18)
    camera((4.7, -.74, 3.96), 39, 55 if view == 'main' else 68)


def drain_pierogi(view):
    pan = pot(0)
    hob(pan, Heat.LOW)
    top = water_surface(pan, lambda f: WATERLINE-.15*ease(f, 34, 43), start=2, stop=22)
    spoon = skimmer()
    batch = [_crescent(pan, True) for _ in range(3)]
    # Bring the head under the front pocket while it is still floating.
    centers = {}
    for f in FRAMES:
        reach, lift = ease(f, 1, 25), ease(f, 33, 75)
        z = 2.83+(FLOAT-2.83)*ease(f, 19, 33)+7.53*lift
        xy = (0, -2.42-1.64*reach+.94*lift)
        centers[f] = (*xy, z)
        key(spoon, f, centers[f])
        key(batch[0], f, (0, -5.52+1.46*reach+.94*lift, max(z, FLOAT)))
        for i in (1, 2):
            pos, rot = _position(i, .057*sin(.1*f))
            key(batch[i], f, (*pos, FLOAT+.12*cos(f*.27+i)), rot)
    ripple(top, (0, -3.64), 38, 4.29, 19)
    for i, x in enumerate((-2.62, -1.12, .38, 1.88)):
        runoff({f: (x, y-.61, z-.25) for f, (_, y, z) in centers.items()}, 48+3*i, 89+4*i)
    camera((3.48, -.6, 9.17), 42, 34 if view == 'main' else 61, 8)


def serve_pierogi(view):
    dish = plate(glaze='#669aa5')
    for side in (-1, 1):
        for end in (-1, 1):
            piece = _crescent(dish, True)
            piece.location = (side*4.06, end*5.18, FLOOR)
            piece.rotation_euler.z = -.16*side
    spoon = skimmer()
    serving = _crescent(dish, True)
    for f in FRAMES:
        reach, slide = ease(f, 1, 38), ease(f, 48, 77)
        x = 5.84*(1-reach)-1.12
        height = FLOOR+.38+7.13*(1-reach)
        key(serving, f, (x, 0, height-.38*ease(f, 73, 82)))
        key(spoon, f, (x+8.13*slide+25*ease(f, 87, 105), 0, height+7*ease(f, 78, 101)))
    for x in (-5.85, 1.58, 5.8):
        steam(dish, x, 5.28, 2, 4.82, x)
    camera((1.65, 0, 1.95), 47, 53 if view == 'main' else 72, -6)
