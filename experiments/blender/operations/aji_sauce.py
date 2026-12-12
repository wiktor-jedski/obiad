"""Thicken bread and aromatics, fold in the shreds and finish with evaporated milk."""

from math import cos, pi, radians, sin, tau
from random import Random

from assets.appliances.hob import Heat, hob
from assets.containers.tin import SMALL_INSIDE, tin
from assets.cookware.pot import POT_FLOOR, POT_R, pot
from assets.ingredients.aji_toppings import parmesan, pecan
from assets.ingredients.poached_chicken import shred
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, group, mesh, tube
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.liquids import horizontal_cut, liquid
from effects.simmer import simmer, swirl
from operations.aji_fry import OIL_LEVEL, fried_vegetables
from operations.bread_stock import PUREE, pour_bread
from operations.oil import GOLD
from operations.pour import flow, tip
from operations.slide import slide
from operations.spoon_work import stirring_spoon
from operations.stir_fry import feed_board

BASE, RICH, CREAMY = '#e39a2e', '#e4a032', '#f4bd51'
BREAD_LEVEL, CHICKEN_LEVEL, FINAL_LEVEL = 3.19, 4.44, 5.34


def _fold(surface, f0, f1, color):
    """Low rounded crests trailing the spoon through thickening sauce."""
    wake = liquid(group('Folding cream', parent=surface))
    for i in range(3):
        start = i*tau/3
        radius = 3.47+1.23*i
        verts, faces = [], []
        for j in range(27):
            t = j/26
            a = start-2.06*t
            for k in range(7):
                r = radius-.91*t+.62*cos(pi*k/6)*sin(t*pi)
                z = (.29+.07*i)*sin(t*pi)*sin(pi*k/6)-.025
                verts.append((r*cos(a), r*sin(a), z))
                n = len(verts)-1
                if k and j:
                    faces.append((n-8, n-7, n, n-1))
        mesh('Velvety ridge', verts, faces, color, parent=wake, smooth=True)
    for f in FRAMES:
        t = ease(f, f0, f1)
        key(wake, f, (0, 0, -.032), (0, 0, tau*t))
        scale_at(wake, f, (1, 1, ease(f, f0, f0+13)*(1-ease(f, f1-6, f1+5))))


def _pan(level, color, *, start, finish, reduce=False):
    pan = pot(0)
    hob(pan, Heat.TO_LOW if reduce else Heat.LOW)
    surface = group('Sauce surface', parent=pan)
    sauce = liquid(cyl('Ají sauce', (0, 0, 0), POT_R-.061, 1, color, parent=pan, n=96))
    for f in FRAMES:
        z = level(f)
        key(sauce, f, (0, 0, (z+POT_FLOOR)/2))
        scale_at(sauce, f, (1, 1, z-POT_FLOOR))
        key(surface, f, (0, 0, z))
    for i in range(3):
        liquid(tube('Sauce highlight', arc(7.84, i*2+.1, i*2+.64, .014), .064, '#ffdc7f', surface))
    pan_steam(pan, warming=False)
    simmer(group('Low simmer', parent=surface), gentle=True)
    _fold(surface, start, finish, color)
    spoon = stirring_spoon(start, finish, height=level(finish)+.16, path=(3.45, 3.12))
    spoon.parent = group('Stirring pass')
    key(spoon.parent, start-18, (0, 0, 52))
    key(spoon.parent, start-4, (0, 0, 0))
    return pan, surface


def _aromatics(pan, level, *, start, finish, first=False):
    layer = fried_vegetables(pan)
    base_rotation = layer.rotation_euler.z
    for f in FRAMES:
        turn = ease(f, start, finish)
        # Bits of pepper and golden onion remain just proud of the sauce.
        rise = level(f)-OIL_LEVEL
        sink = .26*ease(f, 24, 76) if first else .26
        key(layer, f, (0, 0, rise-sink), (0, 0, base_rotation+tau*turn))


def thicken(view):
    def level(f):
        return OIL_LEVEL+(BREAD_LEVEL-OIL_LEVEL)*ease(f, 21, 56)

    color = tint(GOLD, [(20, GOLD), (48, PUREE), (91, BASE)])
    pan, surface = _pan(level, color, start=49, finish=98, reduce=True)
    _aromatics(pan, level, start=49, finish=98, first=True)
    bowl = pour_bread(level)
    bowl.parent = group('Empty blending bowl')
    key(bowl.parent, 56, (0, 0, 0))
    key(bowl.parent, 77, (-21, 0, 0))
    for i in range(3):
        swirl(surface, i)
    cam = camera((-.9, 0, 7.01), 50, 61 if view == 'main' else 68)
    key(cam, 51, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=51)
    cam.data.ortho_scale = 43
    key(cam, 86, (4.72, cam.location.y, cam.location.z))
    cam.data.keyframe_insert('ortho_scale', frame=86)


def _additions(surface, start=None, end=None, *, loading_level=None):
    layer = group('Creamed chicken', parent=surface)
    layer['role'] = 'soft'
    rng = Random(783)
    if loading_level:
        poses = feed_board(None, 14, 46, travel=8.16)
        # Follow the board in world coordinates relative to the rising sauce.
        for f, (lip, _) in poses.items():
            lip.z -= loading_level(f)
    # The board runs from pecans at the tipping edge to shredded meat at the back.
    entries = [(pecan, .96+1.62*row, (col-3)*1.48, 14+row*4+col%3, .78)
               for row in range(2) for col in range(7)]
    entries += [(parmesan, 4.38+1.81*row, (col-3)*1.47, 22+row*4+col%3, .92)
                for row in range(3) for col in range(7)]
    entries += [(shred, 11.01+.72*tier, (col-4)*1.21, 41+tier*2+col%3, 1.94)
                for tier in range(2) for col in range(9)]
    for i, (builder, x, y, release, clearance) in enumerate(entries):
        meat = builder is shred
        if meat:
            piece = shred(layer, (0, 0, 0), i, width=1.07, length=3.55+.36*sin(i))
            dz = .06 if x < 11.5 else .84
        else:
            piece = builder(layer, i)
            dz = .04
        a = i*2.39996
        r = (6.24 if meat else 7.35)*(.23+.77*rng.random()**.59)
        tx, ty = r*cos(a), r*sin(a)
        yaw = rng.uniform(-pi, pi)
        exposed = -.19 if meat else -.47 if builder is pecan else -.66
        if loading_level:
            slide(piece, poses, release, x, y, dz, 0, (tx, ty, .015), yaw, clearance)
            key(piece, release+17, (tx, ty, .05))
            key(piece, 86+i%11, (tx, ty, exposed))
        else:
            piece.location = tx, ty, exposed
            piece.rotation_euler.z = yaw
    if start is not None:
        for f in FRAMES:
            key(layer, f, rot=(0, 0, tau*ease(f, start, end)))
    return layer


def finished_sauce(surface):
    """The two floating layers at the end of the last stir, for ladling."""
    vegetables = fried_vegetables(surface)
    vegetables.location.z = -OIL_LEVEL-.26
    return vegetables, _additions(surface)


def enrich(view):
    def level(f):
        return BREAD_LEVEL+(CHICKEN_LEVEL-BREAD_LEVEL)*ease(f, 24, 58)

    color = tint(BASE, [(49, BASE), (94, RICH)])
    pan, surface = _pan(level, color, start=67, finish=97)
    _aromatics(pan, level, start=67, finish=97)
    _additions(surface, 67, 97, loading_level=level)
    cam = camera((5.72, 0, 6.31), 44, 60 if view == 'main' else 69)
    key(cam, 48, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=48)
    cam.data.ortho_scale = 40
    key(cam, 73, (1.1, cam.location.y, cam.location.z))
    cam.data.keyframe_insert('ortho_scale', frame=73)


def add_milk(view):
    def level(f):
        return CHICKEN_LEVEL+(FINAL_LEVEL-CHICKEN_LEVEL)*ease(f, 26, 59)

    color = tint(RICH, [(34, RICH), (89, CREAMY)])
    pan, surface = _pan(level, color, start=48, finish=96)
    _aromatics(pan, level, start=48, finish=96)
    _additions(surface, 48, 96)
    can = tin('#3d92bf', small=True)
    milk = '#fff6db'
    profile = [(0, .22), *SMALL_INSIDE, (0, SMALL_INSIDE[-1][1])]
    mask = horizontal_cut('Evaporated milk', profile, milk, can)
    lip = (-4.74, -.47, 16.23)
    angles = tip(can, mask, SMALL_INSIDE, lip, radians(3), 21, 54,
                 approach=1, retreat=(54, 74), offset=-5.45)
    flow('Milk stream', milk, lip, 2.31, level, 1.22, angles, 5)
    can.parent = group('Empty milk tin')
    key(can.parent, 56, (0, 0, 0))
    key(can.parent, 80, (-18, 0, 0))
    for i in range(3):
        swirl(surface, i)
    camera((-1.94, 0, 7.18), 43, 59 if view == 'main' else 66)
