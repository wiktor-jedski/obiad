"""Sweat small onion dice in butter, without browning the cut faces."""

from math import atan2, cos, hypot, pi, sin
from random import Random

from assets.appliances.hob import Heat, hob
from assets.cookware.pot import POT_FLOOR, pot
from assets.ingredients.dice import onion_dice
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import LAST
from effects.frying import pan_steam, sizzle
from operations.melt import melt_butter
from operations.slide import slide, tip_board
from operations.spoon_work import stirring_spoon


def onion(pan, *, adding=False):
    golden, pearl = '#ecc374', '#fff0bd'
    if adding:
        poses = tip_board(pan, 21, 51)
        pearl = tint(pearl, [(48, '#f6f7e9'), (97, pearl)])
        golden = tint(golden, [(48, '#fbefca'), (97, golden)])
    rng = Random(134)
    for i in range(48):
        row, col = divmod(i, 6)
        x = (row-3.5)*1.62+rng.uniform(-.24, .24)
        y = (col-2.5)*1.82+rng.uniform(-.21, .21)
        yaw = rng.uniform(-1.57, 1.57)
        dice = onion_dice(pan, pulp=pearl, peel=golden)
        if adding:
            y0 = (col-2.5)*1.71
            slide(dice, poses, 21+4*row+col%3, 1.1+1.78*row, y0, .56, 0, (x, y, 1.15), yaw)
        radius, angle = hypot(x, y), atan2(y, x)
        for f in range(62, LAST+1) if adding else (1,):
            stir = ease(f, 63, 98) if adding else 1
            u = ease(f, 62, 100) if adding else 1
            a = angle+stir*(5.68-.45*radius)
            h = 1-.52*u
            key(dice, f, (radius*cos(a), radius*sin(a), .59+.56*h), (0, 0, yaw+a-angle))
            scale_at(dice, f, (1-.08*u, 1-.18*u, h))


def sweat(view):
    pan = pot(-5)
    hob(pan, Heat.MEDIUM)
    melt_butter(pan, POT_FLOOR, 8.44)
    onion(pan, adding=True)
    mount = group('Left approach', parent=pan)
    mount.rotation_euler.z = pi
    key(mount, 43, (-24, 0, 0))
    key(mount, 54, (0, 0, 0))
    spoon = stirring_spoon(62, 98, height=2.84, path=(3.91, 3.48))
    spoon.parent = mount
    sizzle(pan, 22, LAST+1, .61)
    pan_steam(pan, warming=True)
    camera((.62, 0, 7.61), 44, 54 if view == 'main' else 68)
