"""A 2:1 vinaigrette: season, screw the lid shut and emulsify by shaking."""

from math import cos, pi, sin, tau

from mathutils import Euler, Vector

from assets.containers.dressing_jar import BASE, RADIUS, RIM, dressing_jar
from assets.ingredients.seasoning import peppercorn, salt_crystal
from assets.utensils.shaker import shaker
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import ball, group, lathe
from core.timing import FRAMES
from effects.liquids import cut_liquid, horizontal_cut, set_level
from operations.citrus import squeeze_lemon
from operations.crostini import frame_camera
from operations.oil import GOLD
from operations.seasoning import _emit
from operations.vinaigrette import BALSAMIC, MIXED

AREA = pi*RADIUS**2
LEVEL = BASE+85/AREA


def _mustard(jar):
    spoon = tasting_spoon()
    mound = group('Whole grain mustard', parent=jar)
    mound['role'] = 'soft'
    lathe('Mustard paste', [(0, -.68), (.57, -.65), (1.1, -.51), (1.49, -.21),
                            (1.62, .02), (1.14, .22), (0, .35)], '#c28a24', parent=mound)
    for i in range(31):
        a, r = i*2.39, .26*i**.5
        ball('Mustard seed', (r*cos(a), r*sin(a), .34-.14*r*r), (.13, .14, .12),
             '#6d341b' if i%2 else '#ffbc3a', mound)
    for f in range(1, 23):
        tilt = 2.19*(ease(f, 4, 11)-ease(f, 13, 22))
        x = 1.36+3*(1-ease(f, 1, 6))+27*ease(f, 12, 22)
        key(spoon, f, (x, 0, 12.54), (0, -tilt, 0))
        if f <= 10:
            key(mound, f, (x, 0, 12.54), (0, -tilt, 0))
        else:
            t = min(1, (f-10)/9)
            key(mound, f, (1.36-1.6*t, 0, 12.54-8.04*t*t), (0, -tilt, 0))
    scale_at(mound, 62, (1,)*3)
    scale_at(mound, 77, (0,)*3)


def _pinch(jar, pepper, start):
    side = 1 if pepper else -1
    tool, holes = shaker(pepper=pepper)
    for f in range(start-7, start+16):
        reach = ease(f, start-7, start)-ease(f, start+6, start+15)
        wave = sin(1.46*(f-start))
        pos = Vector((side*(24-22*reach), 8*(1-reach), 13.42+.32*wave))
        rot = Euler((.38, -side*(2.33+.14*wave), 0))
        key(tool, f, pos, rot)
        if start <= f <= start+6 and not (f-start)%2:
            hole = pos+rot.to_matrix() @ (holes[f%5]+Vector((0, 0, .42)))
            spec = peppercorn(jar, hole) if pepper else salt_crystal(jar, hole, f)
            _emit(spec, f, f+9)
            for dt in range(10):
                t = dt/9
                p = hole.lerp(Vector((side*.67, .81*cos(f), LEVEL-.34)), t)
                p.z = hole.z+(LEVEL-.34-hole.z)*t*t
                key(spec, f+dt, p)


def shake_dressing(view):
    jar, cap = dressing_jar(with_cap=True)
    inner = [(0, BASE), (RADIUS-.01, BASE), (RADIUS-.01, RIM), (0, RIM)]
    vinegar = tint(BALSAMIC, [(65, BALSAMIC), (88, MIXED)])
    oil = tint(GOLD, [(64, GOLD), (73, '#cb7617'), (90, MIXED)])
    low = horizontal_cut('Balsamic', inner, vinegar, jar)
    high = horizontal_cut('Olive oil', inner, oil, jar)
    top = next(o for o in jar.children if o.modifiers.get(high.name))
    cut_liquid(top, low, 'DIFFERENCE')
    _mustard(jar)
    squeeze_lemon((0, 0, LEVEL), 21, 32)
    _pinch(jar, True, 34)
    _pinch(jar, False, 42)
    cam = camera((0, 0, 9), 36)
    for f in FRAMES:
        seal = ease(f, 52, 61)
        key(cap, f, (0, 0, RIM+26*(1-seal)), (0, 0, -2.91*ease(f, 60, 67)))
        shake = ease(f, 65, 73)-ease(f, 94, 103)
        wave = tau*(f-65)/9
        a = .48*shake*sin(wave)
        z = (4.42+1.6*cos(wave))*shake
        key(jar, f, (3.4*shake*sin(wave)-4*sin(a), 0, z), (0, a, 0))
        # Both circular free surfaces remain horizontal through the shake. Neither cuts the floor or lid.
        set_level(low, f, z+(BASE+25/AREA)*cos(a))
        set_level(high, f, z+(BASE+(75+5*ease(f, 18, 22)+5*ease(f, 26, 36))/AREA)*cos(a))
        close = ease(f, 53, 67)
        frame_camera(cam, f, (0, 0, 9.42-2.67*close), 37-9*close, (22 if view == 'main' else 31)-6*close)
