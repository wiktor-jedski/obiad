"""Scald the ribbons with hot stock, cover the bowl and drain over the wire basket."""

from math import cos, pi, sin, tau

import bpy

from assets.cookware.basket import basket
from assets.cookware.batter_bowl import INTERIOR, batter_bowl
from assets.cookware.glass_lid import wide_lid
from assets.cookware.pot import POT_FLOOR, pot
from assets.cookware.salad_bowl import FLOOR, RIM, bowl
from assets.ingredients.fresh_cabbage import SAVOY, WILTED, shredded
from core.camera import camera
from core.materials import finish, tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import horizontal_cut, liquid, set_level
from effects.steam import steam
from operations.crostini import frame_camera
from operations.pour import flow
from operations.tip_fillings import liquid_angles, pivot, slip

STOCK = '#eca538'
CHARGE = 500
# The softened leaves displace part of the stock inside the bowl.
WET = CHARGE+138


def _soften(parent):
    palette = [tint(a, [(25, a), (93, b)]) for a, b in zip(SAVOY, WILTED)]
    for i, leaf in enumerate(shredded(parent)):
        for k, color in enumerate(palette):
            leaf.data.materials[k] = color
        x, y, z = leaf.location
        for f in (20+i%6, 48+i%7, 91):
            h = 1-.36*ease(f, 20+i%6, 91)
            key(leaf, f, (x, y, FLOOR+(z-FLOOR)*h))
            scale_at(leaf, f, (1, 1, h))


def steep(view):
    shell = bowl()
    _soften(shell.parent)
    stock = translucent('Clear chicken stock', STOCK, .61)
    bath = horizontal_cut('Steeping broth', [(0, FLOOR), *shell['cavity'], (0, RIM)], stock, shell.parent)
    for f in FRAMES:
        set_level(bath, f, FLOOR+1.72*ease(f, 18, 56))
    source = batter_bowl()

    def lip(f):
        x = 3.1+5.4*(1-ease(f, 2, 13))+28*ease(f, 54, 72)
        return x, 0, 15.1

    angles = liquid_angles(source, INTERIOR, 'Hot broth', STOCK, CHARGE, lip, 13, 51)
    pivot(source, *INTERIOR[-1], lip,
          lambda f: angles.get(f, angles[13]*ease(f, 2, 13) if f < 13 else pi/2*(1-ease(f, 55, 69))))
    flow('Broth stream', STOCK, lip, -3.1, lambda f: 3.87-.94*ease(f, 20, 59), 1.07, angles, 5,
         highlight='#ffec8b', ripples=False)
    for i, x in enumerate((-4, -.4, 3.7)):
        curl = steam(shell.parent, x, 1.41, 3.05, 7.8, i)
        for f, size in ((17, 0), (34, 1), (64, 1), (85, 0)):
            scale_at(curl, f, (size,)*3)
    lid = wide_lid(12.59)
    key(lid, 55, (-39, 0, 16))
    key(lid, 75, (0, 0, 14.2))
    key(lid, 91, (0, 0, 6.9))
    cam = camera((5, 0, 9), 56)
    for f in FRAMES:
        close = ease(f, 69, 97)
        frame_camera(cam, f, (5-5*ease(f, 57, 78), 0, 10.7-5.3*close), 61-16*close,
                     (40 if view == 'main' else 56)+4*close, 8)


def sieve():
    root = group('Wire basket')
    insert = basket()
    insert.parent = root
    insert.rotation_euler.z = pi/2
    return root


def drained_sites():
    for level in range(3):
        for j in range(8):
            a = tau*j/7+level*1.71
            r = 5.34 if j < 7 else 0
            yield (r*cos(a), r*sin(a), .72*level), a+pi/2


def drained():
    pieces = sorted(shredded(None, cooked=True), key=lambda o: o.location.x)
    for piece, (position, yaw) in zip(pieces, drained_sites(), strict=True):
        piece.location, piece.rotation_euler.z = position, yaw
    return pieces


def _collect(insert):
    pan = pot(0)
    pan.rotation_euler.z = pi/2
    broth = liquid(cyl('Collected stock', (0, 0, 0), 8.86, 1, finish('Stock', STOCK, .24), .04, pan))
    for f in FRAMES:
        depth = 2*ease(f, 30, 66)
        key(broth, f, (0, 0, POT_FLOOR+depth/2))
        scale_at(broth, f, (1, 1, depth))
    for i in range(12):
        a = -.19-(pi-.38)*i/11
        site = (6.2*cos(a), 6.2*sin(a), 10.1)
        runoff({f: site for f in FRAMES}, 22+i%4, 97-i*2)
    for ob in bpy.context.scene.objects:
        if ob.name.startswith(('Draining water', 'Water bead')):
            ob.active_material = bpy.data.materials['Stock']
    insert.location.z = 10.3


def drain(view):
    insert = sieve()
    _collect(insert)
    shell = bowl()
    profile = list(shell['cavity'])
    radius, height = profile[-1]

    def lip(f):
        return 3.1+7*(1-ease(f, 2, 17))+36*ease(f, 71, 89), 0, 23.65

    color = translucent('Steeping stock', STOCK, .61)
    angles = liquid_angles(shell.parent, profile, 'Steeping broth', color, WET, lip, 17, 56)

    def angle(f):
        if f < 17:
            return angles[17]*ease(f, 2, 17)
        if f < 56:
            return angles[f]
        return pi/2+.24*ease(f, 56, 68)-1.81*ease(f, 72, 90)

    poses = pivot(shell.parent, radius, height, lip, angle)
    flow('Stock into sieve', STOCK, lip, -3.1, lambda f: 10.3+1.83*ease(f, 48, 71), 1.15,
         angles, 5, ripples=False)
    pieces = sorted(shredded(None, cooked=True), key=lambda o: o.location.x)
    for i, (leaf, (pos, yaw)) in enumerate(zip(pieces, drained_sites(), strict=True)):
        x, y, z = pos
        slip(leaf, poses, 28, 42+i, (x, y, z+10.3), yaw, radius=radius, height=height, margin=2.5)
    cam = camera((8, 0, 16), 67)
    for f in FRAMES:
        close = ease(f, 65, 87)
        up = ease(f, 24, 53)-close
        low = ease(f, 54, 74)-ease(f, 91, 104)
        frame_camera(cam, f, (9-9*close, 0, 17+6*up-7.5*close), 69+18*up-28*close,
                     (35 if view == 'main' else 51)-11*up-13*close-13*low, 7)
