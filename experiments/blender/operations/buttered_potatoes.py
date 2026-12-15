"""Melt butter, add cubed potatoes, steam under glass and dust with paprika."""

from math import cos, hypot, pi, sin, tau

from mathutils import Euler, Vector

from assets.appliances.hob import Heat, hob
from assets.cookware.board import board
from assets.cookware.glass_lid import SEAT, glass_lid
from assets.cookware.pot import POT_FLOOR, pot
from assets.ingredients.roots import PITCH, cube
from assets.utensils.shaker import shaker
from assets.utensils.spoons import wooden_spoon
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import box, group
from core.timing import FRAMES
from effects.steam import steam
from operations.crostini import frame_camera
from operations.melt import melt_butter
from operations.seasoning import shake

SPACING = 1.88
TOP = POT_FLOOR+3*PITCH
GOLD = '#f6c65c'
TURN = 4.93


def _carrier(pan):
    lip = group('Potato carrier', parent=pan)
    lip['body'] = lip.name
    slab = board()
    slab.parent = lip
    slab.rotation_euler.z = -pi/2
    slab.location.x = 13
    poses = {}
    for f in range(1, 84):
        start = ease(f, 18, 30)
        leave = ease(f, 69, 83)
        advance = max(0, min(7, (f-32)/5))
        x = -4.43+advance*SPACING+43*(1-start+leave)
        a = .24*start-.23*leave
        poses[f] = (x, a)
        key(lip, f, (x, 0, 11), (0, -a, 0))
    return poses


def _slide_stack(stack, col, x, y, poses):
    # Hold the tiers together until touchdown. Successive columns leave at
    # equal intervals, arriving left to right with a clear path to the floor.
    start = 32+5*col
    for f in range(1, start+1):
        edge, angle = poses[f]
        d = min(3.42+2.55*col, .51*(start-f)-1.12)
        key(stack, f, (edge+d*cos(angle), y, 11+d*sin(angle)+.063), (0, -angle, 0))
    origin = stack.location.copy()
    for dt in range(1, 11):
        t = dt/10
        key(stack, start+dt, (origin.x+(x-origin.x)*t, y, origin.z+(POT_FLOOR-origin.z)*t*t),
            (0, -.24*(1-t), 0))


def _potatoes(pan, *, poses=None, cooking=False):
    layer = group('Cubed potatoes', parent=pan)
    layer['inside'] = pan['wall']
    for column in range(8):
        for row in range(8):
            x, y = SPACING*(column-3.5), SPACING*(row-3.5)
            if hypot(abs(x)+PITCH/2, abs(y)+PITCH/2) > 8.6:
                continue
            stack = group('Potato stack', (x, y, POT_FLOOR), layer)
            gap = column in (5, 6) and row in (3, 4)
            for i in range(2 if gap else 3):
                die = cube(stack)
                die['body'] = die.name
                die.location.z = (PITCH+.006)*i+.006
                die.rotation_euler.z = .048*sin(row*1.72+column*3.6+i*1.93)
                if poses is None:
                    color = ('#ffde87', GOLD, '#ffd276')[(row+3*i+column*2)%3]
                    die.children[0].active_material = (tint(color, [(12, '#ffe4a0'), (98, color)])
                                                       if cooking else mat(color))
            if poses:
                _slide_stack(stack, column, x, y, poses)
    return layer


def add_potatoes(view):
    pan = pot(0)
    hob(pan, Heat.TO_MEDIUM)
    melt_butter(pan, POT_FLOOR, 8.51, 1, 29, tbsp=2)
    _potatoes(pan, poses=_carrier(pan))
    shake(pan, [(3.77, 0, 2.67)], pepper=False, first=86, duration=11,
          level=TOP, surface=lambda x, y: TOP+.3)
    jar = next(obj for obj in pan.children if obj.name == 'Salt shaker')
    entry = group('Salt approach', parent=pan)
    jar.parent = entry
    key(entry, 76, (0, 0, 54))
    key(entry, 84, (0, 0, 0))
    cam = camera((0, 0, 0), 54)
    for f in FRAMES:
        wide = ease(f, 12, 31)-ease(f, 69, 92)
        frame_camera(cam, f, (4+9*wide, 0, 6+3*wide), 48+30*wide,
                     47 if view == 'main' else 59, 0)


def _hot_pan(cooking=False):
    pan = pot(0)
    hob(pan, Heat.MEDIUM)
    layer = _potatoes(pan, cooking=cooking)
    for x in (-5.1, 2.71, 5.41):
        plume = steam(pan, x, 3.18, TOP, 7.4, x)
        if cooking:
            scale_at(plume, 41, (0,)*3)
            scale_at(plume, 55, (1,)*3)
    return pan, layer


def stir_potatoes(view):
    _, layer = _hot_pan(cooking=True)
    lid = glass_lid()
    for f in FRAMES:
        place = ease(f, 1, 20)
        lift = ease(f, 38, 51)
        leave = ease(f, 46, 61)
        key(lid, f, (-7*(1-place)-37*leave, 0, SEAT+8.41*(1-place+lift)))
    plume = steam(lid, -4.21, 3.1, 2.03, 6.1, .32)
    scale_at(plume, 21, (0,)*3)
    scale_at(plume, 34, (1,)*3)
    scale_at(plume, 46, (0,)*3)
    spoon = wooden_spoon()
    for f in FRAMES:
        # Release the mound before the second sweep, then re-enter the gap
        # between the upper cubes without disturbing the covered lower tiers.
        move = .53*ease(f, 62, 76)+.47*ease(f, 81, 95)
        a = TURN*move
        key(layer, f, rot=(0, 0, a))
        rise = 1-ease(f, 49, 62)+ease(f, 95, 105)
        lift = 1.91*(ease(f, 75, 78)-ease(f, 78, 82))
        key(spoon, f, (4.27*cos(a)+32*rise, 4.27*sin(a), TOP+.72+lift+7*rise**.5), (0, 0, a))
    camera((0, 0, 8.74), 49, 45 if view == 'main' else 56, 6)


def paprika_potatoes(view):
    pan, layer = _hot_pan()
    layer.rotation_euler.z = TURN
    jar, holes = shaker(pan, pepper=False)
    next(obj for obj in jar.children if obj.name == 'Salt jar').active_material = mat('#d14621')
    for f in FRAMES:
        reach = ease(f, 1, 18)-ease(f, 81, 104)
        u = ease(f, 18, 81)
        pulse = .38*sin(f*.74)
        pos = Vector((7-10*u+35*(1-reach), 3.7*sin(u*tau), 13.4+pulse))
        rot = Euler((.46, -2.21*reach+.28*pulse, 0))
        key(jar, f, pos, rot)
        if not 18 <= f <= 81:
            continue
        start = pos+rot.to_matrix() @ (holes[2+f%2]+Vector((0, 0, .28)))
        for j in range(3):
            x = start.x-1.6+.81*j+.52*sin(2*f+j)
            y = start.y+.91*cos(3*f+1.89*j)
            # Keep each little pinch on a cube face rather than in a seam.
            a = round((x*cos(TURN)+y*sin(TURN))/SPACING-.5)
            b = round((y*cos(TURN)-x*sin(TURN))/SPACING-.5)
            if (a in (1, 2) and b in (-1, 0)) or hypot(a+.5, b+.5) > 3.54:
                continue
            dx = SPACING*(a+.5)+.57*cos(f*1.72+j)
            dy = SPACING*(b+.5)+.57*sin(f*.65+j)
            target = Vector((dx*cos(TURN)-dy*sin(TURN), dy*cos(TURN)+dx*sin(TURN), TOP+.055))
            dust = box('Paprika dust', start, (.28, .23, .11), ('#a63111', '#e84e14', '#c83a16')[j],
                       .036, pan, (0, 0, f+j))
            dust['role'] = 'soft'
            hidden_at(dust, f-1, True)
            hidden_at(dust, f, False)
            for dt in range(9):
                t = dt/8
                p = start.lerp(target, t)
                p.z = start.z+(target.z-start.z)*t*t
                key(dust, f+dt, p)
    camera((2.3, 0, 7.64), 43, 49 if view == 'main' else 63, 5)
