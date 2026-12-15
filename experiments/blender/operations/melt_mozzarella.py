"""Stir coarse mozzarella through hot strands and lift a bite to check the seasoning."""

from math import cos, sin
from random import Random

from assets.ingredients.spaghetti import GOLD, strands
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import group
from operations.grate_mozzarella import grated
from operations.mince_base import deep_pan
from operations.seasoning import shake
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep
from operations.toss_pasta import BASE, MIX, filling, resting_paths, surface

CREAM = '#ffe4a3'
STIR = 4.65


def _melt(parent, level, *, adding):
    if adding:
        poses = feed_board(None, 17, 41, travel=10.4, height=12.4)
    rng = Random(621)
    cheese = []
    for i, pair in enumerate(grated(parent)):
        x, y, z = pair.location
        row = i%4
        layer = i//28
        release = 17+row*6+i//4%3+layer
        u = 3.04*(row-1.5)+rng.uniform(-1, 1)
        v = 1.86*y+rng.uniform(-.42, .42)
        h = level(u, v)
        yaw = rng.uniform(-3, 3)
        if adding:
            slide(pair, poses, release, x+7.35, y, z, pair.rotation_euler.z,
                  (u, v, h+z), yaw, clearance=1.36)
        for f in range(54, 104, 3) if adding else (102,):
            melt = ease(f, 54+layer*2, 102)
            # The shavings stretch along the stroke and settle between the coils.
            a = .97*melt
            loc = (u*cos(a)-v*sin(a), u*sin(a)+v*cos(a), h+z-(z+.42)*melt)
            scale = (1+.64*melt, 1-.26*melt, 1-.72*melt)
            if adding:
                key(pair, f, loc, (0, 0, yaw+a))
                scale_at(pair, f, scale)
            else:
                pair.location, pair.rotation_euler.z, pair.scale = loc, yaw+a, scale
        cheese.append(pair)
    return cheese


def pasta_pan(*, adding=False, serving=False):
    pan = deep_pan(steam_z=4.5)
    pasta = group('Hot pasta', parent=pan)
    filling_group = group('Mixed through', parent=pasta)
    filling_group.rotation_euler.z = MIX
    lines = resting_paths()
    mixed = filling(filling_group, lines)
    color = tint(GOLD, [(54, GOLD), (99, CREAM)]) if adding else CREAM
    bed = strands(filling_group, lines[:-25] if serving else lines, color)
    bed.location.z = BASE
    level = surface(lines)

    def landing(x, y):
        return level(x*cos(MIX)+y*sin(MIX), y*cos(MIX)-x*sin(MIX))

    cheese = _melt(pasta, landing, adding=adding)
    if adding:
        sweep(pan, 56, 97, STIR, depth=1.65)
        stir_layer(pasta, 56, 97, STIR)
    else:
        pasta.rotation_euler.z = STIR
    return pan, mixed, cheese, lines


def melt(view):
    pasta_pan(adding=True)
    camera((0, .54, 5.96), 63, 42 if view == 'main' else 56)


def taste(view):
    pan, mixed, _, lines = pasta_pan()
    # Scoop an actual piece from the top of the mince, not a second hidden sample.
    candidates = [obj for obj in mixed if obj.name.startswith('Mince crumble') and obj.location.z > 5]
    a = STIR+MIX
    bite = min(candidates, key=lambda o: (o.location.x+3*sin(a))**2+(o.location.y+3*cos(a))**2)
    u, v, h = bite.location
    x, y = u*cos(a)-v*sin(a), u*sin(a)+v*cos(a)
    bite.parent = pan
    spoon = tasting_spoon()
    for f in range(1, 59):
        dip = 1-ease(f, 1, 19)
        up = ease(f, 22, 38)
        leave = ease(f, 40, 58)
        pos = x+5*dip+4*up, y-2*dip-4*up-46*leave, h+.1+6*dip+7.4*up+2*leave
        key(spoon, f, pos, (0, 0, .25))
        key(bite, f, (x, y, h) if f < 20 else (pos[0], pos[1], pos[2]-.1))
    level = surface(lines)
    holder = group('Final seasoning', parent=pan)
    holder['wall'] = pan['wall']
    holder.location.z = 1.8
    shake(holder, [], pepper=True, level=5.5, first=70, duration=13,
          surface=lambda x, y: level(x*cos(a)+y*sin(a), y*cos(a)-x*sin(a))-1.61)
    jar = next(obj for obj in holder.children if obj.type == 'EMPTY')
    key(jar, 47, (41, -5.7, 13.32))
    camera((0, 0, 5.4), 63, 42 if view == 'main' else 55)
