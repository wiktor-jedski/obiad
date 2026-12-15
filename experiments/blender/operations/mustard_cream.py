"""Whisk a honey-mustard roux, stream in sour cream and season it."""

from math import cos, sin
from random import Random

import bpy

from assets.cookware.batter_bowl import FLOOR, RADIUS, batter_bowl
from assets.ingredients.custard import streak
from assets.ingredients.flour import flour_mound
from assets.utensils.whisk import whisk
from core.camera import camera
from core.materials import finish, mat, tint
from core.motion import ease, key, scale_at
from core.palette import SOUR_CREAM
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.liquids import liquid
from operations.cover import jug_pour
from operations.cream_gratin import _level
from operations.crostini import frame_camera
from operations.dry_teaspoon import season_by_spoon
from operations.seasoning import shake
from operations.spice_mix import add_spoonful
from operations.whisk import stir_phase

BASE = '#dfa528'
CREAM = '#ffe39e'
VOLUME = 489


def _whisk(bowl, level, *, cream):
    start = 10 if cream else 48
    tool = whisk()
    shade = tint(BASE, [(start, BASE if cream else '#b96914'), (85, CREAM if cream else BASE)])
    pool = liquid(cyl('Mustard sauce', (0, 0, FLOOR), 7.1, 1, shade, .1, bowl, n=96))
    ribbons = [streak(bowl, i, (SOUR_CREAM if i%2 else '#eeae1d') if cream else
                      ('#f9d56d' if i%2 else '#a85415')) for i in range(8)]
    for f in FRAMES:
        a = stir_phase(14+80*(f-start)/(96-start))
        rise = 1-ease(f, start-2, start+5)+.58*ease(f, 90, 105)
        z = level(f)
        dx = -1.72 if cream else -.44-36*(1-ease(f, 39, 48))
        key(tool, f, (dx+2.86*cos(a), 3.28*sin(a), FLOOR+.18+.38*(z-FLOOR)+8.15*rise),
            (.14, -.19 if cream else .35, .1*cos(a)))
        key(pool, f, (0, 0, (z+FLOOR)/2))
        width = 1+(RADIUS/7.1-1)*ease(z, FLOOR, 1.24)
        scale_at(pool, f, (width, width, z-FLOOR))
        for i, ribbon in enumerate(ribbons):
            t = ease(f, start+i, start+16+i)*(1-ease(f, 76+i, 98))
            key(ribbon, f, (0, 0, z+.013+i*.002), (0, 0, -.77*i+a*(.87-.061*i)))
            scale_at(ribbon, f, (t, t, 1))


def base(view):
    bowl = batter_bowl()
    # Measured honey is already in the bottom of the bowl; the flour sits
    # separately on its surface until the balloon whisk reaches the base.
    flour = flour_mound(bowl, Random(148))
    for f in range(47, 74):
        t = ease(f, 47, 73)
        a = .28+2.6*t
        key(flour, f, (2.47*cos(a), 2.47*sin(a), 1.2-.22*t), (0, 0, a))
        scale_at(flour, f, (1-t, 1+.43*t, 1-t))
    for i, y in enumerate((2.12, -2.09)):
        add_spoonful(bowl, 'Dijon mustard', '#efbe28', -2.79, y, 13+23*i, .83, 75+6*i)
    _whisk(bowl, lambda f: .86+.24*ease(f, 47, 77), cream=False)
    cam = camera((0, 0, 0), 43)
    for f in FRAMES:
        closer = ease(f, 39, 62)
        frame_camera(cam, f, (6.2-6*closer, 0, 7-1.6*closer), 39-9*closer,
                     58 if view == 'main' else 68, 3)


def whisk_cream(view):
    bowl = batter_bowl()

    def level(f):
        return 1.1+(_level(VOLUME)-1.1)*ease(f, 22, 79)

    _whisk(bowl, level, cream=True)
    jug = jug_pour((5.42, 0, 16.61), level, start=17, end=74, contact=22.3,
                   offset=5.1, width=.95, color=SOUR_CREAM)
    jug.parent = group('Withdraw cream jug')
    key(jug.parent, 82, (0, 0, 0))
    key(jug.parent, 101, (24, 0, 0))
    cam = camera((0, 0, 0), 44)
    for f in FRAMES:
        closer = ease(f, 80, 105)
        frame_camera(cam, f, (4.4-4.4*closer, 0, 8.21-2*closer), 42-11*closer,
                     52 if view == 'main' else 67, 1)


def nutmeg(target, release, height):
    points = []
    for i in range(12):
        x = (i%3-1)*1.58+.29*sin(i)
        y = -2.72+1.24*(i//3)+.19*cos(i)
        points.append((x, y, height(x, y)))
    season_by_spoon(target, points, release, herbs=True)
    spoon = bpy.data.objects['Tasting spoon']
    key(spoon, release-23, (36, 68, 11.6))
    mound = next(o for o in spoon.children if o.name == 'Marjoram')
    mound.name = 'Ground nutmeg'
    mound.active_material = mat('#ae6136')
    for obj in target.children:
        if obj.name.startswith('Seasoning flake'):
            obj.active_material = mat('#ae6136')
            obj.name = 'Nutmeg flakes'


def season(view):
    bowl = batter_bowl()
    z = _level(VOLUME)
    liquid(cyl('Mustard sauce', (0, 0, (z+FLOOR)/2), RADIUS-.03, z-FLOOR,
               finish('Mustard cream', CREAM, .22), .12, bowl, n=96))
    # Reserve the central patch for the final spoonful of nutmeg.
    occupied = [(0, -.62, 3.28), (-6.7, 3, 1.42), (-6.81, -2, 1.4), (6.88, 2, 1.67), (6.8, -3, 1.39)]
    for pepper, first in ((False, 13), (True, 45)):
        shake(bowl, occupied, pepper=pepper, level=z, first=first, duration=5,
              surface=lambda x, y: z+.04)
        name = 'Pepper shaker' if pepper else 'Salt shaker'
        jar = next(obj for obj in bowl.children if obj.name == name)
        key(jar, first+38, (36, jar.location.y, jar.location.z))
    nutmeg(bowl, 90, lambda x, y: z+.04)
    camera((5.4, 0, 7.2), 42, 52 if view == 'main' else 66, 4)
