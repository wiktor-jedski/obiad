"""Fold drained cabbage, seasoned mince and optional beans, then level the filling."""

from math import cos, hypot, pi, sin
from random import Random

from mathutils import Vector

from assets.cookware.basket import RADIUS
from assets.cookware.gratin_dish import FLOOR, gratin_dish
from assets.cookware.skillet import skillet
from assets.cookware.trivet import trivet
from assets.ingredients.kidney_beans import kidney
from assets.utensils.transfer import grain_scoop
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.brown_mince import bed
from operations.crostini import frame_camera
from operations.grease_dish import _film
from operations.mince_filling import _enter_turner
from operations.savoy_skillet import BATCH, browned
from operations.slide import slide
from operations.steep_cabbage import drained, sieve
from operations.stir_fry import sweep
from operations.tip_fillings import pivot, slip


def _tip_basket():
    def lip(f):
        x = 1.8+6*(1-ease(f, 1, 13))+41*ease(f, 33, 45)
        return x, 27*ease(f, 32, 43), 11.6+7*ease(f, 31, 39)

    def angle(f):
        return 1.28*ease(f, 2, 14)+.54*ease(f, 13, 30)-1.82*ease(f, 34, 45)

    return pivot(sieve(), RADIUS, 5.57, lip, angle)


def _scoop():
    tool = grain_scoop()
    poses = {}
    for f in FRAMES:
        approach, retreat = ease(f, 37, 46), ease(f, 67, 80)
        tilt = .42*approach+.17*ease(f, 46, 66)-.59*retreat
        x = -2.77+13.54*max(0, min(1, (f-46)/20))
        lip = Vector((x+55*(1-approach)+35*retreat, 0, 9.84))
        key(tool, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _fold(item, loc, turn, arc, height, animate):
    x, y, z = loc
    for f in range(76, 100) if animate else (99,):
        t = ease(f, 76, 99)
        a = arc*t
        p = x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), z+(height-z)*t
        if animate:
            key(item, f, p, (0, 0, turn+a))
        else:
            item.location, item.rotation_euler.z = p, turn+a


def _mixture(pan=None):
    animate = pan is not None
    mince = browned(pan) if animate else bed(None, **BATCH)
    leaves = sorted(drained(), key=lambda o: o.location.x)
    seeds = [kidney(None, i) for i in range(36)]
    if animate:
        poses = _tip_basket()
        scoop = _scoop()
    for i, leaf in enumerate(leaves):
        x, y, z = leaf.location
        spread = 1.53-.48*z
        target = (spread*x, spread*y, 1.47+.45*z)
        yaw = leaf.rotation_euler.z+.7*sin(2.4*i)
        if animate:
            slip(leaf, poses, 9, 15+round(.71*i), target, yaw, radius=RADIUS, height=5.57, margin=2.61)
        _fold(leaf, target, yaw, 2.9-.077*x, target[2]-.56, animate)
    for i, seed in enumerate(seeds):
        row, lane = divmod(i, 6)
        x, y = 3.35*(row-2.5), 2.29*(lane-2.5)
        height = 1.53 if hypot(x, y) > 8 else 2.13
        if animate:
            slide(seed, scoop, 46+row*4, .81+row*1.52, (lane-2.5)*1.03, .01, 0,
                  (x, y, height), .23*sin(i), clearance=.88)
        _fold(seed, (x, y, height), .23*sin(i), pi, height-.42, animate)
    for i, piece in enumerate(mince):
        r = hypot(*piece.location.xy)
        rise = .88 if i%3 == 0 and r < 8.7 else 0
        _fold(piece, piece.location.copy(), piece.rotation_euler.z, pi-.01*r*r, 1.14+rise, animate)
    return mince, leaves, seeds


def fold(view):
    pan = skillet()
    trivet()
    _mixture(pan)
    sweep(pan, 76, 99, pi, depth=.71)
    _enter_turner(pan, 76)
    cam = camera((3, 5, 6), 70)
    for f in FRAMES:
        close = ease(f, 34, 47)
        frame_camera(cam, f, (4-2*close, 5, 8.4-3.1*close), (74 if view == 'main' else 79)-7*close,
                     (37 if view == 'main' else 53)+4*close, 26)


def _tip_pan():
    trivet(37)
    pan = skillet()

    def lip(f):
        approach = ease(f, 8, 24)
        sweep = ease(f, 25, 57)
        retreat = ease(f, 62, 78)
        x = 37-17.32-(37-17.32+4.4)*approach+14.04*sweep+10.04*retreat
        return x, 0, 4.37+6.84*(ease(f, 1, 10)-ease(f, 76, 85))

    def angle(f):
        return 1.38*ease(f, 11, 25)+.29*ease(f, 26, 58)-1.67*ease(f, 62, 78)

    return pivot(pan, 17.32, 4.37, lip, angle)


def _smooth():
    tool = wooden_turner()
    for f in range(56, 106):
        up = 1-ease(f, 56, 72)+ease(f, 98, 105)
        x = -7.65+15.3*ease(f, 72, 83)-15.3*ease(f, 87, 98)
        y = 2.26-4.52*ease(f, 83, 87)
        # Clear the handles vertically before carrying the turner off to the left.
        key(tool, f, (x-70*ease(up, .38, 1), y, 2.98+12*up), (.19, .013*cos(.17*f), 0))


def filling(*, spreading=False):
    dish = gratin_dish()
    _film(dish, False)
    mince, leaves, seeds = _mixture()
    if spreading:
        poses = _tip_pan()
        _smooth()
    rng = Random(933)
    for items, rows, lanes, width, depth, margin in ((mince, 12, 12, 18.93, 14.14, 1.01),
                                                     (leaves, 4, 6, 13.86, 10.31, 2.68),
                                                     (seeds, 6, 6, 16.4, 12.62, .92)):
        items.sort(key=lambda o: o.location.x)
        for row in range(rows):
            column = sorted(items[row*lanes:(row+1)*lanes], key=lambda o: o.location.y)
            for k, item in enumerate(column):
                x = width*(row/(rows-1)-.5)
                y = depth*(k/(lanes-1)-.5)
                yaw = rng.uniform(-.26, .26)
                release = 25+round(31*row/(rows-1))
                if items is seeds:
                    z = 1.49+.44*((row+k)%2)
                    release += 2
                elif items is mince:
                    x += rng.uniform(-.17, .17)
                    y += rng.uniform(-.13, .13)
                    z = FLOOR+.62+(.83 if (row+2*k)%4 == 2 else 0)
                    yaw *= 4
                    release += k%2
                else:
                    z = 1.42+.41*((row+k)%2)
                    release += 3
                item.parent = dish
                if spreading:
                    packed = min(1.93, z+.47) if items is seeds else z+.47*(1-(x/10)**2)
                    mound = (x*.71, y*.84, packed)
                    rolling = items is seeds
                    slip(item, poses, 15 if rolling else 19, release, mound, yaw,
                         radius=15.64 if rolling else 16.48, height=4.37, margin=margin,
                         roll=5 if rolling else 0)
                    hit = 72+int((x+9)*.6) if y > 0 else 87+int((9-x)*.6)
                    key(item, hit-3, mound)
                    key(item, hit+3, (x, y, z))
                else:
                    item.location = (x, y, z)
                    item.rotation_euler.z = yaw
    return dish


def spread(view):
    filling(spreading=True)
    cam = camera((18, 5, 5), 82)
    for f in FRAMES:
        approach = ease(f, 8, 23)
        leave = ease(f, 61, 85)
        tilt = approach-leave
        frame_camera(cam, f, (19-14*approach-6*leave, 5-5*leave, 6.4+12*tilt-2.2*leave),
                     83+24*tilt-46*leave, (36 if view == 'main' else 49)-14*tilt+15*leave,
                     5-39*tilt)
