"""Plate one glazed cutlet and a spoonful of the finished cabbage mash."""

from math import cos, sin

from assets.cookware.plate import FLOOR, plate
from assets.cookware.salad_bowl import FLOOR as BOWL_FLOOR
from assets.cookware.trivet import trivet
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.skimmer import skimmer
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import lathe
from core.timing import FRAMES
from effects.liquids import liquid
from effects.steam import steam
from operations.crostini import frame_camera
from operations.cutlet_prep import tong_pose
from operations.sauced_cutlets import BAKED, tray
from operations.savoy_mash import _spot, greens_on_mash, mash_bowl
from operations.tong_carry import carry

LEFT = -39.5
RIGHT = 31.7
BASE = FLOOR-1.5


def _chop(plate_root):
    dish, meat = tray(cooked=True)
    trivet(LEFT)
    dish.location.x = LEFT
    cut = meat[-1]
    x, y, z = cut.location
    tongs = grill_tongs('for serving')
    # The sauce on the underside spreads into the plate only after landing.
    spread = liquid(lathe('Pooled mustard cream', [(0, 0), (5.39, 0), (5.76, .12), (5.44, .29),
                           (4.72, .46), (0, .51)], finish('Pan juices', BAKED, .24),
                          (-4.65, 0, FLOOR+.01), plate_root))
    for v in spread.data.vertices:
        a, b, h = v.co
        d = 1+.08*sin(2*a)+.06*cos(2*b)
        v.co = a*d, b*d, h
    for f in FRAMES:
        dx, dz = carry(f-10, 28, (x, z), (-4.65-LEFT, BASE), 9.91)
        dy = y*(1-ease(f, 17, 31))
        key(cut, f, (dx, dy, dz))
        lift = 1-ease(f, 1, 8)+ease(f, 41, 47)
        opening = 1-ease(f, 8, 10)+ease(f, 38, 41)
        tong_pose(tongs, f, (dx+LEFT-46*ease(f, 47, 57), dy, dz+10.2*lift), opening)
        size = ease(f, 38, 54)**.5
        scale_at(spread, f, (size, size, size))
    steam(cut, .27, 1.53, 2.67, 7.1, 2.65)
    steam(dish, -3.1, 3.2, 3.4, 8.44, 1.45)


def _mash():
    body, spuds = mash_bowl()
    body.location = (RIGHT, 0, -1.5)
    for i, leaf in enumerate(greens_on_mash()):
        parent = spuds[i//4]
        leaf.parent = parent
        xyz, angle = _spot(i, 1)
        leaf.location = tuple(a-b for a, b in zip(xyz, parent.location, strict=True))
        leaf.rotation_euler.z = angle
    scoop = spuds[4]
    spoon = skimmer()
    steam(scoop, .49, .85, 2.21, 6.46, 1.9)
    for f in FRAMES:
        reach = ease(f, 43, 53)
        slide = ease(f, 52, 61)
        x, z = carry(f-61, 23, (RIGHT, BOWL_FLOOR-1.5+.34), (5.35, BASE+.4), 10.1)
        y = 2.15-5.47*slide+3.32*ease(f, 65, 80)
        retract = ease(f, 84, 92)
        leave = ease(f, 96, 105)
        # Enter along Y, under the central potato, and slide back out the
        # same way before lifting away from the well. Only soft mash settles.
        key(spoon, f, (x+33*leave, y+5.41*retract, z+9.84*(1-reach)+10*ease(f, 91, 97)))
        key(scoop, f, (x-RIGHT, -3.32+3.32*ease(f, 65, 80),
                       z+1.5-.34*(1-ease(f, 52, 57))-.4*ease(f, 88, 93)))


def serve(view):
    dinner = plate(glaze='#ecf1da')
    dinner.location.z = -1.5
    _chop(dinner)
    _mash()
    cam = camera((0, 0, 0), 81)
    for f in FRAMES:
        across = ease(f, 21, 60)
        close = ease(f, 74, 105)
        frame_camera(cam, f, (-23+42*across-19*close, 0, 6.36-4.1*close),
                     83-12*across-35*close, 46 if view == 'main' else 62, 4)
