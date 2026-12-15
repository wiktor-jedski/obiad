"""Pour, crumble and bake a custard in an open pastry shell."""

from math import cos, pi, sin
from random import Random

from mathutils import Vector

from assets.cookware.batter_bowl import FILL, INTERIOR, RADIUS, RIM, batter_bowl
from assets.ingredients.feta import feta
from assets.ingredients.phyllo import BASE, BLOND, GOLDEN, RAW
from core.camera import camera
from core.geometry import capacity
from core.materials import finish, mat, tint
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from operations.bake_dish import bake, heat_curls
from operations.crostini import frame_camera
from operations.egg_cream import COLOR, LEVEL
from operations.fill_pastry import filling
from operations.line_pastry import shell
from operations.pour import flow, tip_angles, volume

RAW_LEVEL, SET_LEVEL, FINAL_LEVEL = 2.37, 2.73, 2.95
PALE, BAKED = '#ffcc63', '#efad48'


def _tilt_to_volume(profile, amount):
    lo, hi = 0, pi/2
    for _ in range(18):
        a = (lo+hi)/2
        if volume(profile, a, 0) > amount:
            lo = a
        else:
            hi = a
    return (lo+hi)/2


def _drain(level):
    bowl = batter_bowl()
    plane = horizontal_cut('Beaten cream', FILL, COLOR, bowl)
    profile = [(r, h-RIM) for r, h in INTERIOR]
    amount = capacity([*INTERIOR[:-1], (RADIUS, LEVEL)])
    contact = _tilt_to_volume(profile, amount)
    angles = tip_angles(profile, 23, 72, contact)
    lip = (3.1, 0, 12.8)
    for f in FRAMES:
        reach, leave = ease(f, 2, 23), ease(f, 73, 96)
        a = angles.get(f, contact*reach if f < 23 else pi/2*(1-leave))
        key(bowl, f, (lip[0]+RADIUS*cos(a)+RIM*sin(a)+7*(1-reach)+30*leave,
                       0, lip[2]+RADIUS*sin(a)-RIM*cos(a)), (0, -a, 0))
        head = 0
        if f < 23:
            lo, hi = 0, RIM
            for _ in range(14):
                head = (lo+hi)/2
                if volume(profile, a, head) > amount:
                    lo = head
                else:
                    hi = head
        elif f >= 72:
            head = 22
        set_level(plane, f, lip[2]-head)
    flow('Egg mixture stream', COLOR, lip, -3.1, level, .95, angles, 5, highlight='#fff4c9')


def _curds(surface, *, crumble, toast):
    rng = Random(301)
    for i, (curd, center) in enumerate(feta()):
        curd.name = 'Goat cheese'
        curd.parent = surface
        curd['role'] = 'soft'
        release = 12+2*i
        x = center.x*1.89
        y = center.y*2.52
        end = Vector((x, y, .056))
        spin = (rng.uniform(-.24, .24), rng.uniform(-.24, .24), rng.uniform(-.76, .76))
        if crumble:
            start = Vector((x-.9, y*.72, 10.4))
            for f in range(1, release+11):
                split = ease(f, max(1, release-14), release)
                t = ease(f, 1, 72)
                block = Vector((center.x-3.45+5.88*t, center.y, 10.4))
                p = block.lerp(start, split)
                flight = max(0, (f-release)/10)
                p = p.lerp(end, flight)
                p.z = start.z+(end.z-start.z)*(.12*flight+.88*flight**2)
                key(curd, f, p, tuple(v*flight for v in spin))
        else:
            curd.location, curd.rotation_euler = end, spin
        if toast and i%3:
            curd.active_material = toast


def pie(*, pour=False, crumble=False, stage=0, baking=False):
    """The cheese and toppings ride on the same rising, setting surface."""
    colors = (RAW, BLOND, GOLDEN)
    levels = (RAW_LEVEL, SET_LEVEL, FINAL_LEVEL)
    custard = (COLOR, PALE, BAKED)
    cheese = ('#fffbed', '#fff3d4', '#ffdda3')

    def shade(palette):
        if baking:
            return tint(palette[stage], [(39, palette[stage-1]), (68, palette[stage])])
        return palette[stage]

    pan = shell([shade(palette) for palette in zip(*colors, strict=True)])
    filling(pan)
    surface = group('Custard surface', parent=pan)
    material = shade(custard)
    if not baking:
        material = finish('Egg custard', material, .24 if stage == 0 else .52)
    cream = liquid(cyl('Savoury custard', (0, 0, 0), 9.91, 1, material, .105, pan, n=96))

    def level(f):
        if pour:
            return BASE+(RAW_LEVEL-BASE)*ease(f, 28, 77)**.7
        if baking:
            return levels[stage-1]+(levels[stage]-levels[stage-1])*ease(f, 39, 68)
        return levels[stage]

    for f in (FRAMES if pour or baking else (1,)):
        radius = ease(f, 28, 62)**.45 if pour else 1
        height = level(f)
        key(cream, f, (0, 0, (height+BASE)/2))
        scale_at(cream, f, (radius, radius, height-BASE))
        key(surface, f, (0, 0, height))
    if pour:
        _drain(level)
    else:
        _curds(surface, crumble=crumble, toast=mat(shade(cheese)) if stage else None)
    return pan, surface


def pour_custard(view):
    pie(pour=True)
    cam = camera((0, 0, 4), 55)
    for f in FRAMES:
        closer = ease(f, 75, 103)
        frame_camera(cam, f, (7.5*(1-closer), 0, 9.35-6.94*closer), 57-16*closer,
                     (37 if view == 'main' else 48)+9*closer)


def crumble_chevre(view):
    pie(crumble=True)
    camera((0, 0, 4.65), 43, 42 if view == 'main' else 57, 8)


def first_bake(view):
    pan, _ = pie(stage=1, baking=True)
    bake(view, pan)
    heat_curls(pan, SET_LEVEL, start=58)
