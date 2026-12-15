"""Measure wet and dry seasonings, then draw them through oil with the wooden spoon."""

from math import cos, pi, sin, tau

from assets.cookware.mixing_bowl import BOWL_INNER, mixing_bowl
from assets.ingredients.seasoning import seasoning_flake
from assets.ingredients.white_sausage import GLAZE
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.materials import finish, mat, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from operations.crostini import frame_camera
from operations.oil import GOLD
from operations.spice_mix import pour_tablespoon
from operations.spoon_work import stirring_spoon

LEVEL = 1.49


def _pool(f):
    return .46+.61*ease(f, 35, 44)+(LEVEL-1.07)*ease(f, 76, 96)


def marinade(bowl, *, mixing=False, brush=None):
    color = tint(GOLD, ((74, GOLD), (94, GLAZE))) if mixing else finish('Honey glaze', GLAZE, .17)
    plane = horizontal_cut('Marinade', [(0, .49), *BOWL_INNER, (0, 4)], color, bowl)
    herbs = liquid(group('Marjoram flecks', parent=bowl))
    for i in range(25):
        a, r = 2.4*i, .53+.48*(i%6)
        flake = seasoning_flake(herbs, (r*cos(a), r*sin(a), -.061), i)
        flake.active_material = mat(('#637126', '#635321', '#91a033')[i%3])
    for f in FRAMES:
        t = ease(f, 76, 96) if mixing else 1
        level = _pool(f) if mixing else LEVEL-.76*brush(f)
        set_level(plane, f, level)
        key(herbs, f, (0, 0, level), (0, 0, t*tau*1.52))
        s = t if mixing else 1-.27*brush(f)
        scale_at(herbs, f, (s, s, .57*t))


def _teaspoon(label, color, size, hit, x, y, *, dry=False):
    spoon = tasting_spoon()
    for part in spoon.children:
        if hit > 9:
            hidden_at(part, hit-10, True)
            hidden_at(part, hit-9, False)
        hidden_at(part, hit+10, False)
        hidden_at(part, hit+11, True)
    mound = group(label+' measure')
    mound['role'] = 'soft'
    ball(label, (0, 0, 0), size, finish(label, color, .59 if dry else .22), mound)
    if dry:
        for i in range(15):
            a = i*2.39
            r = .61+.25*cos(i)
            pos = (size[0]*r*cos(a), size[1]*r*sin(a), size[2]*(1-r*r)**.5)
            grain = seasoning_flake(mound, pos, i)
            grain.active_material = mat(color)
            grain.scale = (.69, .66, .72)
            key(grain, hit, pos)
            key(grain, hit+6, (pos[0]*1.36, pos[1]*1.36, pos[2]*.94))
    depth = size[2]-.66
    for f in range(max(1, hit-9), hit+11):
        arrive = 1-ease(f, max(1, hit-9), hit-4)
        leave = ease(f, hit+1, hit+8)
        tilt = 2.46*(ease(f, hit-4, hit)-ease(f, hit+3, hit+8))
        sx = x-(4 if hit == 7 else 32)*arrive
        sy = y+1.24+31*leave
        key(spoon, f, (sx, sy, 9.16), (-tilt, 0, pi))
        if f <= hit:
            key(mound, f, (sx, sy-depth*sin(tilt), 9.16+depth*cos(tilt)), (tilt, 0, 0))
    for f in range(hit+1, 97):
        t = min(1., (f-hit)/6)
        flatten = ease(f, hit+6, hit+9)
        mix = ease(f, 78, 96)
        z = max(.5, _pool(f)-.13)+size[2]*(1-.59*flatten)
        a = mix*1.52*tau
        start = 9.16+depth*cos(2.46)
        py = y+(1.24-depth*sin(2.46))*(1-t)
        key(mound, f, (x*cos(a)-py*sin(a), x*sin(a)+py*cos(a), start+(z-start)*t*(.22+.78*t)),
            (2.46+(.68 if not dry else -2.46)*t, 0, a))
        scale_at(mound, f, (1+.16*flatten+mix, 1+.17*flatten-.75*mix, (1-.52*flatten)*(1-mix)))
    for child in mound.children:
        hidden_at(child, 95, False)
        hidden_at(child, 96, True)


def mix_marinade(view):
    bowl = mixing_bowl()
    marinade(bowl, mixing=True)
    _teaspoon('Mustard', '#edb728', (1.32, 1.32, .67), 7, -1.32, 0)
    _teaspoon('Honey', '#cf7210', (1.32, 1.32, .67), 19, 1.32, 0)
    pour_tablespoon('Oil', GOLD, (0, 2.35, 9.6), _pool, 30, 39)
    _teaspoon('Marjoram', '#6b821f', (1.45, 1.45, .96), 49, 0, 1.26, dry=True)
    _teaspoon('Paprika', '#ca3112', (1.16, 1.16, .43), 60, -.83, -1.38, dry=True)
    _teaspoon('Salt', '#fff8ee', (.96, .96, .34), 71, 1.54, -.82, dry=True)
    spoon = stirring_spoon(79, 99, height=2.76, path=(1.11, 1.04), turns=1.54, retreat=(.51, 4.1))
    approach = group('Spoon approach')
    spoon.parent = approach
    key(approach, 67, (28, 0, 21))
    key(approach, 77, (0, 0, 0))
    cam = camera((0, 0, 0), 33)
    for f in FRAMES:
        oil = ease(f, 20, 29)-ease(f, 40, 48)
        stir = ease(f, 71, 82)
        frame_camera(cam, f, (-1.6+6.6*oil+3*stir, 0, 6.1), 35+6*oil-7*stir,
                     (44 if view == 'main' else 55)+9*stir, 1)
