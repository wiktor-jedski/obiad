"""Tip the pan around its rolled rim. Carry the deglazed juices into the braise."""

from math import cos, pi, sin

from mathutils import Vector

from assets.cookware.pot import STOCK_FLOOR, stockpot
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.dice import minced_garlic, onion_dice
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from effects.steam import steam
from operations.chuck_batches import HEIGHT, load
from operations.cover import jug_pour
from operations.deglaze import ARC, FLESH, JUICE, SKIN, aromatic_spots
from operations.pour import flow, tip, volume

MEAT_TOP = STOCK_FLOOR+2*HEIGHT
JUS = -3.2
WATERLINE = MEAT_TOP-.38
BROTH = '#be622c'
LIP = (-4.2, 0, 12.35)
INTERIOR = [(14, FLOOR), (15, .53), (15.6, 1), (17.23, 3.92), (17.32, 4.37)]
CONTACT = .29


def broth(pot, color, level):
    body = liquid(cyl('Braising liquid', (0, 0, 0), 8.96, 1, color, parent=pot, n=96))
    surface = group('Braise surface', parent=pot)
    for r, a in ((8.44, .7), (7.5, 1.94), (8.35, 3.16), (8.18, 5.46)):
        liquid(tube('Jus glint', arc(r, a, a+.47, .02), .084, '#ffd388', surface))
    for f in FRAMES:
        h = level(f)
        key(body, f, (0, 0, (STOCK_FLOOR+h)/2))
        scale_at(body, f, (1, 1, h-STOCK_FLOOR))
        key(surface, f, (0, 0, h))
        scale_at(surface, f, (ease(f, 24, 42),)*3 if h < JUS else (1,)*3)
    return surface


def _spots():
    for garlic in (False, True):
        for r, a in aromatic_spots(garlic):
            moved = 4 if garlic else 5
            theta = a+ARC*moved*(.57 if r > 9 else 1)
            yield r*cos(theta), r*sin(theta), garlic


def cooked_onions(parent, poses=None):
    for i, (x, y, garlic) in enumerate(sorted(_spots(), reverse=True)):
        if garlic:
            part = minced_garlic(parent)
            part.active_material = mat('#fab86d')
            part['role'] = 'soft'
        else:
            part = onion_dice(parent, pulp=FLESH[-1], peel=SKIN[-1])
        h = (.325 if garlic else .56)*.63
        part.scale = (.92, .9, .63)
        # The onion sinks between the cuts; a scatter stays on their upper faces.
        target = Vector((x*.48, y*.48, MEAT_TOP+h-.06 if i%3 == 0 else JUS))
        part.location = target
        part.rotation_euler.z = i*1.72
        if poses is None:
            continue
        release = 31+i*38//49
        for f in range(1, release+1):
            tilt = poses[f]
            t = ease(f, 16, release)
            along = x+(17.36-x)*t
            bottom = FLOOR+.24+h+3.57*ease(along, 14., 17.36)
            dx, dz = along-17.32, bottom-4.37
            pos = Vector(LIP)+Vector((dx*cos(tilt)+dz*sin(tilt), y*(1-t), dz*cos(tilt)-dx*sin(tilt)))
            key(part, f, pos, (0, tilt, i*1.72))
        for dt in range(1, 8):
            t = dt/7
            mid = pos.lerp(target, t)
            mid.z = pos.z+(target.z-pos.z)*t*t
            key(part, release+dt, mid, (0, tilt*(1-t), i*1.72))


def _pan(level):
    pan = skillet()
    pivot = group('Low lip pivot')
    pan.parent = pivot
    pan.rotation_euler.z = .91*pi
    plane = horizontal_cut('Deglazed jus', [(0, FLOOR), *INTERIOR, (0, 4.37)], JUICE, pan)
    angles = tip(pivot, plane, INTERIOR, LIP, CONTACT, 22, 75,
                 approach=1, retreat=(83, 105), offset=-38)
    # A shallow frying pan loses its high-side contact before it reaches the
    # pouring angle. Integrate the remaining chords instead of exposing the base early.
    profile = [(r, z-4.37) for r, z in INTERIOR]
    full = volume(profile, CONTACT, 0)
    for f in range(1, 23):
        a = CONTACT*ease(f, 1, 22)
        angles[f] = a
        key(pivot, f, (LIP[0]-17.32*cos(a)-4.37*sin(a), 0,
                       LIP[2]+17.32*sin(a)-4.37*cos(a)), (0, a, 0))
        lo, hi = 0, 4
        for _ in range(14):
            mid = (lo+hi)/2
            if volume(profile, a, mid) > full:
                lo = mid
            else:
                hi = mid
        set_level(plane, f, LIP[2]-lo)
    flow('Pan stream', JUICE, LIP, 3.48, level, 1.07,
         {k: v for k, v in angles.items() if k >= 22}, 7, highlight='#ff9362')
    return angles


def pour_pan(view):
    pot = stockpot(0)
    load(pot)

    def level(f):
        return STOCK_FLOOR+(JUS-STOCK_FLOOR)*ease(f, 29, 82)

    broth(pot, JUICE, level)
    poses = _pan(level)
    cooked_onions(pot, poses)
    cam = camera((-12.7, -2.7, 21.3 if view == 'main' else 17.9), 89,
                 47 if view == 'main' else 62, 3)
    home = cam.location.copy()
    for f in range(84, 106):
        t = ease(f, 84, 105)
        key(cam, f, home+Vector((12.7, 2.7, -17.9))*t)
        cam.data.ortho_scale = 89-47*t
        cam.data.keyframe_insert('ortho_scale', frame=f)


def top_up(view):
    pot = stockpot(0)
    load(pot)
    cooked_onions(pot)

    def level(f):
        return JUS+(WATERLINE-JUS)*ease(f, 26, 87)

    broth(pot, tint(BROTH, [(25, JUICE), (89, BROTH)]), level)
    jug_pour((3.1, 0, 16.97), level, contact=9.1)
    steam(pot, -3.2, 3.1, .32, 9.2, 1)
    camera((4.8, 0, 4.95), 47, 55 if view == 'main' else 67, 1)
