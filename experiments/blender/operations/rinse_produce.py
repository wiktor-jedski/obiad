"""Roll vegetables through a tap jet, blot on folded paper, then stand or trim."""

from math import cos, pi, sin

import bpy

from assets.cookware.board import board
from assets.fixtures.faucet import faucet
from assets.ingredients.courgette import HALF, R, whole
from assets.ingredients.pepper_cups import RIM, cap, cup
from assets.utensils.knife import knife
from core.camera import camera
from core.materials import finish, translucent
from core.motion import ease, hidden_at, key, scale_at
from core.palette import WATER
from core.primitives import ball, group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import liquid
from effects.rinse_water import tap_jet
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.pat_dry import pat_dry


def _hide(root, f, hidden):
    for child in root.children_recursive:
        hidden_at(child, f, hidden)


def _wash(x, end, height, bottom, travel):
    tap, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    tap.location.x = x
    for f, angle in ((1, .31), (6, .99), (end-4, .99), (end, .31)):
        key(lever, f, rot=(0, angle, 0))
    # The jet runs in tap-local coordinates, so the water and its highlights
    # must share the tap transform as well as their own height curve.
    tap_jet(translucent('Rinse', WATER, .76), lambda _: height, 2, end)
    bpy.context.scene.objects['Running water'].parent = tap
    for j in range(3):
        edge = {f: (x+.77*(j-1), travel(f)+.92*(j-1), bottom+.16*abs(j-1)) for f in FRAMES}
        runoff(edge, 9+j, end+7+j)
        for start in range(10+j, end, 5):
            bead = liquid(ball('Spray', (0, 0, 0), (.19, .19, .23), '#a5e9f4', tap))
            a = start*1.41
            for t in range(7):
                u = t/6
                key(bead, start+t, ((.4+1.9*u)*cos(a), .36+2*u*sin(a), height+1.2*sin(pi*u)-u*u))
                scale_at(bead, start+t, (sin(pi*u)**.5,)*3)
    return tap


def wash_peppers(view):
    cam = camera((0, 0, 0), 40)
    for i in range(8):
        fruit = cup(i)
        lid = cap(i, fruit)
        lid.location.z = RIM
        if i:
            fruit.location = (19+8.27*(i%4), -4.5+9*(i//4), 0)
            fruit.rotation_euler.z = .53*i
        else:
            washing = fruit

    def travel(f):
        return 2.4*sin((f-8)*.16)

    _wash(0, 34, 1.24, -5.42, travel)
    paper = pat_dry((10, 0, 5.94), 6, 6, 55, 77, water=True)
    key(paper, 42, (10, 18, 19))
    key(paper, 91, (10, 28, 20))
    for f in FRAMES:
        roll = 2*pi*ease(f, 6, 41)
        dry = ease(f, 41, 54)
        stand = ease(f, 74, 96)
        a = pi/2*(1-stand)
        z = -2.04+4.35*dry+3.1*sin(pi*stand)+1.9*stand
        key(washing, f, (10*dry+9*stand, (1-dry)*travel(f)+4.21*sin(a)-4.5*stand,
                         z-4.21*cos(a)), (a, roll, 0))
        wide = ease(f, 65, 98)
        frame_camera(cam, f, (8*dry+22*wide, 0, 2+2.2*wide), 39+12*wide,
                     (27 if view == 'main' else 41)+7*wide)


def trim(view):
    x = -44
    board()
    root, stem, tip = whole()
    tool = knife()
    cam = camera((0, 0, 0), 46)

    def travel(f):
        return -5.7+11.4*ease(f, 5, 25)

    tap = _wash(x, 21, .94, -3.86, travel)
    # The board remains still and clear of the tap. Bring in the knife only
    # after the dry vegetable has reached the cutting station.
    _hide(tool, 1, True)
    _hide(tool, 64, False)
    _hide(tap, 1, False)
    _hide(tap, 63, True)
    holder = group('Blot along squash', (x+15, 0, 0))
    holder.rotation_euler.z = pi/2
    towel = pat_dry((0, 0, 2*R), 17, 5, 36, 55, water=True)
    towel.parent = holder
    key(towel, 29, (0, 20, 32))
    key(towel, 64, (0, 21, 17))
    for f in FRAMES:
        blot = ease(f, 27, 36)
        move = ease(f, 53, 65)
        key(root, f, (x+15*blot+29*move, (1-blot)*travel(f),
                      -1.38+3.86*blot+3.3*sin(pi*move)), (0, 2*pi*ease(f, 2, 27), 0))
        follow = 2.8*(ease(f, 1, 21)-1)
        frame_camera(cam, f, (x+15*blot+29*move, follow, 2+move), 42+8*move,
                     (27 if view == 'main' else 40)+14*move)
    key(tool, 64, (40, -HALF, 5.85))
    for sign, part, hit, dz in ((-1, stem, 76, .24), (1, tip, 94, .11)):
        stroke(tool, hit, (0, sign*HALF), 0, 3.65, 5.7, 13)
        for f in range(hit, hit+10):
            t = ease(f, hit, hit+9)
            key(part, f, (-4.2*t, sign*1.42*t, -dz*t))
    key(tool, 105, (1, 7, 6))
