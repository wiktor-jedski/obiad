"""Sweat layered onion dice in butter, then toss in roasted roots and dry sherry."""

from math import atan2, cos, hypot, pi, sin
from random import Random

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.dice import onion_dice
from assets.ingredients.red_radish import diced_radish
from assets.utensils.transfer import transfer_board
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.materials import tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl
from core.timing import FRAMES, LAST
from effects.frying import sizzle
from effects.liquids import liquid
from operations.bake_dish import heat_curls
from operations.butter import butter_film
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.spice_mix import small_pour

FLESH, PEEL = '#efb891', '#b34b60'
ANGLE = 1.18


def _tip_dice(roots):
    board = transfer_board()
    poses = {}
    for f in range(1, 60):
        enter = ease(f, 1, 12)
        leave = ease(f, 42, 59)
        tilt = .32*enter+.21*ease(f, 13, 41)-.51*leave
        speed = .47 if roots else .51
        edge = -2.35+9*(1-enter)+speed*max(0, f-13)+25*leave
        lip = Vector((edge, 0, 7.73))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _turn(start):
    turner = wooden_turner()
    for f in FRAMES:
        rise = 1-ease(f, start-8, start)+ease(f, 96, LAST)
        turn = ease(f, start, 97)
        a = pi-4.9*turn
        radius = 6.9-2.56*sin(pi*turn)
        # Approach from the cook's side, clear of the board and departing sherry bowl.
        front = 1-ease(f, start-9, start)
        key(turner, f, (radius*cos(a)+43*(1-ease(f, start-16, start-5)),
                        radius*sin(a)-13*front-6*rise, .64+9.3*rise), (.41, 0, a-.38))


def _swirl(x, y, t, *, second=False):
    r, a = hypot(x, y), atan2(y, x)
    theta = a-(4.91-.17*r)*t
    radius = r+t*((-.7 if second else 1.2)+.55*sin(4*a+r))
    return radius*cos(theta), radius*sin(theta)


def vegetables(*, onion_stage=False, radish_stage=False):
    """Use exactly the same landing, sauté and second toss coordinates in each shot."""
    rng = Random(107)
    if onion_stage:
        flesh = tint(FLESH, [(42, '#fff0e9'), (97, FLESH)])
        peel = tint(PEEL, [(42, '#9d275c'), (97, PEEL)])
    else:
        flesh, peel = FLESH, PEEL
    poses = _tip_dice(radish_stage) if onion_stage or radish_stage else None
    cuts = []
    for roots in (False, True):
        if roots and onion_stage:
            break
        for row in range(10 if roots else 8):
            for col in range(8 if roots else 7):
                die = diced_radish() if roots else onion_dice(pulp=flesh, peel=peel)
                height = .505 if roots else .56
                release = 13+row*(3 if roots else 4)+col%2
                width = 1.36 if roots else 1.78
                lane = col-(3.5 if roots else 3)
                x = -6.73+(release-13)*(.47 if roots else .51)+rng.uniform(-.28, .28)
                y = lane*2.15+rng.uniform(-.34, .34)
                yaw = rng.uniform(-.8, .8)
                if (roots and radish_stage) or onion_stage:
                    slide(die, poses, release, .96+row*width, lane*(1.29 if roots else 1.5),
                          height, 0, (x, y, FLOOR+height), yaw, clearance=.93)
                if not roots and not onion_stage:
                    x, y = _swirl(x, y, 1)
                    yaw -= 4.7
                first = release+10 if roots or onion_stage else 1
                for f in (range(first, LAST+1) if poses else (LAST,)):
                    move = ease(f, 53 if onion_stage else 73, 99)
                    soft = ease(f, first, 98) if onion_stage else 1
                    u, v = _swirl(x, y, move, second=not onion_stage)
                    if roots:
                        h = height
                        spin = pi/2*round(1.43*sin(row+col*4))*move
                    else:
                        h, spin = height*(1-.41*soft), 0
                        if onion_stage:
                            scale_at(die, f, (1-.08*soft, 1-.12*soft, 1-.41*soft))
                        else:
                            die.scale = (.92, .88, .59)
                    loc, rot = (u, v, FLOOR+h), (spin, 0, yaw-4.7*move)
                    if poses:
                        key(die, f, loc, rot)
                    else:
                        die.location, die.rotation_euler = loc, rot
                cuts.append((die, h))
    return cuts


def _sherry(pan):
    sherry = translucent('Dry sherry', '#e98527', .68)

    def level(f):
        return FLOOR+.071+.16*ease(f, 49, 74)

    small_pour('Dry sherry', sherry, (-2.42, 0, 12), level, 44, 64, height=1.65, width=.52)
    juice = liquid(cyl('Sherry reduction', (0, 0, 0), 11.84, .16, sherry, .08, pan))
    for f in FRAMES:
        hot = ease(f, 49, 74)
        dry = ease(f, 75, 102)
        spread = (hot*(1-dry))**.5
        scale_at(juice, f, (spread, spread, hot*(1-dry)))
        key(juice, f, (0, 0, FLOOR+.071+.08*hot*(1-dry)))


def saute(view, *, roots):
    pan = skillet()
    pan.rotation_euler.z = ANGLE
    skillet_hob(pan, Heat.MEDIUM)
    film, glints = butter_film(pan)
    if roots:
        _sherry(pan)
        for item in (film, *glints):
            scale_at(item, 74, (1,)*3)
            scale_at(item, 104, (0,)*3)
    vegetables(onion_stage=not roots, radish_stage=roots)
    _turn(73 if roots else 53)
    sizzle(pan, 1, LAST+1, FLOOR+.12)
    heat_curls(pan, 1.29, strength=.74)
    camera((-1.4, .94, 3.38), 61, 43 if view == 'main' else 59)
