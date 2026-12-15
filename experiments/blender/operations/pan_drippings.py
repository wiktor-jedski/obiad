"""Pour off a shallow film of pan juices, then cover the seasoned strips."""

from math import cos, sin

import bpy

from assets.appliances.hob import Heat
from assets.cookware.glass_lid import wide_lid
from assets.cookware.salad_bowl import FLOOR
from core.camera import camera
from core.geometry import Surface
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from effects.steam import steam
from operations.clarified_butter import fry_pan
from operations.pour import flow, tip_angles, volume
from operations.seasoning import shake
from operations.skimmer_batches import BOWL_X, JUICE, resting_beef

DEPTH = .19


def _collect(bowl, *, pouring=False):
    pool = liquid(cyl('Collected juices', (0, 0, FLOOR+DEPTH/2), 9.91, DEPTH,
                      finish('Rich juices', JUICE, .24), .036, bowl, n=96))
    if pouring:
        for f in range(35, 83):
            fill = ease(f, 35, 82)
            scale_at(pool, f, (fill**.34, fill**.34, fill**.32))
            key(pool, f, (0, 0, FLOOR+DEPTH*.5*fill**.32))


def juice_head(profile, tilt, amount, upper):
    # The initial thin layer reaches the low lip well after the pan starts tipping.
    lo, hi = 0., upper
    for _ in range(16):
        u = (lo+hi)/2
        if volume(profile, tilt, u) > amount:
            lo = u
        else:
            hi = u
    return hi


def first_spill(profile, amount):
    lo, hi = .025, 1.
    for _ in range(17):
        mid = (lo+hi)/2
        if volume(profile, mid, 0) > amount:
            lo = mid
        else:
            hi = mid
    return hi


def pour_juices(view):
    pan = fry_pan(Heat.HIGH)
    pivot = group('Tilt over bowl')
    pan.parent = pivot
    cavity = list(bpy.data.objects[pan['wall']]['cavity'])
    radius, height = cavity[-1]
    juice = finish('Pan juices', JUICE, .24)
    plane = horizontal_cut('Pan juices', [(0, cavity[0][1]), *cavity, (0, height)], juice, pan)
    profile = [(r, h-height) for r, h in cavity]
    amount = 59
    hi = first_spill(profile, amount)
    angles = tip_angles(profile, 31, 78, hi)
    lip = (BOWL_X-3.1, 0, 12.62)
    for f in FRAMES:
        reach, leave = ease(f, 8, 31), ease(f, 80, 99)
        key(pan, f, rot=(0, 0, 1.17+.69*(ease(f, 2, 22)-ease(f, 92, 105))))
        tilt = angles.get(f, hi*reach if f < 31 else 1.12*(1-leave))
        tilt = min(1.12, tilt)
        dx = lip[0]-radius*cos(tilt)-height*sin(tilt)
        z = height+(lip[2]-height)*(ease(f, 2, 20)-ease(f, 93, 105))
        key(pivot, f, (dx*(reach-leave), 0, z+radius*sin(tilt)-height*cos(tilt)), (0, tilt, 0))
        head = juice_head(profile, tilt, amount, height) if f < 31 else 0
        set_level(plane, f, z-head if f < 78 else -2)
    bowl = resting_beef(BOWL_X)
    _collect(bowl, pouring=True)
    flow('Juice stream', juice, lip, 3.1, lambda f: FLOOR+DEPTH*ease(f, 35, 82), .76, angles, 4)
    camera((9, 0, 7.72), 81, 57 if view == 'main' else 68)


def season_strips(bowl, level, *, firsts=(13, 43), duration=14):
    graph = bpy.context.evaluated_depsgraph_get()
    strips = [Surface.evaluated(o, graph) for o in bowl.children if o.name.startswith('Beef strip')]

    def landing(x, y):
        top = level
        for s in strips:
            if s.lo[0]-.38 < x < s.hi[0]+.38 and s.lo[1]-.38 < y < s.hi[1]+.38:
                for dx, dy in ((0, 0), (.28, 0), (-.28, 0), (0, .28), (0, -.28)):
                    hit = s.tree.ray_cast((x+dx, y+dy, 4), (0, 0, -1))[0]
                    if hit:
                        top = max(top, hit.z)
        return top+.275

    occupied = []
    for pepper, first in zip((False, True), firsts):
        shake(bowl, occupied, pepper=pepper, first=first, duration=duration, surface=landing)
        jar = bpy.data.objects['Pepper shaker' if pepper else 'Salt shaker']
        key(jar, first+duration+27, (37, jar.location.y, jar.location.z))


def season_beef(view):
    bowl = resting_beef()
    _collect(bowl)
    season_strips(bowl, FLOOR+DEPTH)
    lid = wide_lid(12.59)
    key(lid, 60, (-40, 0, 14))
    key(lid, 83, (0, 0, 11.6))
    key(lid, 99, (0, 0, 6.9))
    for x in (-5.9, 1.8):
        curl = steam(bowl, x, 2.4, 2.24, 8, x)
        scale_at(curl, 65, (1,)*3)
        scale_at(curl, 97, (1, 1, .52))
    camera((2.3, 0, 6.91), 46, 45 if view == 'main' else 59)
