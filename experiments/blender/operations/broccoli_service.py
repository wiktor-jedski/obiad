"""Set aside two cooked forks, portion the hot purée and return one fork to each bowl."""

from math import cos, pi, sin

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.dipping_dish import FLOOR, dipping_dish
from assets.cookware.pot import POT_FLOOR, pot
from assets.cookware.serving_bowl import FILL_PROFILE, fill_height, porcelain
from assets.cookware.trivet import trivet
from assets.ingredients.chives import chive
from assets.utensils.herb_board import herb_board
from assets.utensils.herb_tongs import herb_tongs
from assets.utensils.sauce_ladle import EXTERIOR, INTERIOR, LIP_RADIUS, RADIUS, ladle
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group, lathe
from core.timing import FRAMES
from effects.liquids import cut_liquid, horizontal_cut, set_level
from effects.simmer import ripple, simmer
from effects.steam import steam
from operations.broccoli_pot import (
    BED,
    COOKED,
    FORKS,
    HOT,
    PUREE,
    RESERVE,
    SMOOTH,
    broth,
    crown,
    vegetables,
)
from operations.pea_stock import _cover
from operations.pour import flow, tip_angles
from operations.stock_ladle import AREA, CONTACT, DOSE
from operations.tong_carry import carry

LEFT, RIGHT = -11.2, 10.6
TRAY = 21.7
LANES = (-7.36, 7.36)
PLATED = fill_height(DOSE)


def _transfer(forks, first, duration, gap, *, returning=False):
    """Grip the two stems in turn. Keep the pads closed until each is supported."""
    tongs, arms = herb_tongs()
    yaw = -pi/2
    for number, i in enumerate(RESERVE):
        hit = first+number*(duration+gap)
        last = hit+duration
        x, y = FORKS[i]
        if returning:
            source, target = (0, FLOOR), (TRAY, PLATED-1.42)
            ty = LANES[number]
        else:
            source, target = (x, BED), (TRAY, FLOOR)
            ty = y
        side = 1 if i%2 else -1
        # The cut half-stem is 0.84 cm across at 5 mm from its cut face.
        pad = Vector((-.797, -side*2.18, 1.47))
        if not number and not returning:
            key(tongs, 11, (19, 0, 10.77), (0, 0, yaw))
        if not number:
            key(tongs, hit-9, Vector((source[0], y, 7.5))+pad, (0, 0, yaw))
        for f in range(hit-3, last+4):
            t = f-hit
            px, pz = carry(t, duration, source, target, 8.86)
            py = y+(ty-y)*ease(t, .21*duration, .79*duration)
            if hit <= f <= last:
                key(forks[i], f, (px, py, pz))
            key(tongs, f, Vector((px, py, pz))+pad, (0, 0, yaw))
            opened = 1-ease(f, hit-3, hit)+ease(f, last, last+3)
            for sign, arm in arms:
                key(arm, f, rot=(sign*(-.066+.133*opened), 0, 0))
        key(tongs, last+7, (target[0]+pad.x, ty+pad.y, 9.41))
        if not number:
            key(tongs, last+gap-7, (source[0]+pad.x, -y-pad.y, 9.41))
    key(tongs, last+15, (TRAY+(22 if returning else 16), 5, 11.84))


def reserve(view):
    pan = pot(0)
    top, _ = broth(pan, COOKED, HOT, heat=Heat.LOW)
    _, forks = vegetables(pan, cooked=True)
    simmer(top, gentle=True)
    _cover(False)
    dipping_dish(TRAY)
    _transfer(forks, 27, 24, 21)
    for i, f in zip(RESERVE, (31, 76)):
        ripple(top, FORKS[i], f, 2.71)
    camera((9.32, 0, 6.43), 49, 48 if view == 'main' else 64)


def _bowl(x, y, level, *, start=None):
    bowl = porcelain(x)
    bowl.location.y = y
    plane = horizontal_cut('Served purée', FILL_PROFILE, PUREE, bowl)
    top = group('Hot serving', parent=bowl)
    for f in FRAMES:
        height = level(f) if callable(level) else level
        set_level(plane, f, height)
        key(top, f, (0, 0, height))
    for i, dx in enumerate((-1.73, 1.12)):
        plume = steam(top, dx, 2.38, .13, 7.72+i*2.14, 2.3*i+y)
        if start:
            scale_at(plume, start, (0,)*3)
            scale_at(plume, start+13, (1,)*3)
    return top


def serve(view):
    pan = pot(LEFT)
    trivet(LEFT)
    starts = (1, 53)

    def level(f):
        return SMOOTH-DOSE/AREA*sum(ease(f, start+11, start+18) for start in starts)

    _, soup = broth(pan, PUREE, level)
    spoon = ladle()
    displacement = lathe('Cup displacement', [*EXTERIOR, (3.92, LIP_RADIUS), (0, LIP_RADIUS)],
                         PUREE, parent=spoon)
    cut_liquid(soup, displacement, 'DIFFERENCE')
    fill = horizontal_cut('Carried purée', [(0, INTERIOR[0][1]), *INTERIOR, (0, 0)], PUREE, spoon)
    for start, lane in zip(starts, LANES):
        a, b = start+25, start+41
        lip = RIGHT-1.92, lane, 10.69
        angles = tip_angles(INTERIOR, a, b, CONTACT)

        def receiving(f, first=a+4, last=b+4):
            return fill_height(DOSE*ease(f, first, last))

        _bowl(RIGHT, lane, receiving, start=a+6)
        flow('Broccoli stream', PUREE, lip, 2.04, receiving, 1.23, angles, 4, highlight='#d5ec83')
        immersion = level(start)-.44
        assert immersion+EXTERIOR[0][1] > POT_FLOOR+.05
        assert immersion+LIP_RADIUS < level(start+11)
        for f in range(start, start+53):
            t = f-start
            dip = ease(t, 0, 7)-ease(t, 11, 18)
            reach = ease(t, 17, 25)-ease(t, 44, 52)
            angle = angles.get(f, CONTACT*ease(t, 21, 25) if f < a else pi/2*(1-ease(t, 42, 48)))
            x = LEFT+RADIUS+(lip[0]-LEFT-RADIUS)*reach
            z = lip[2]+(immersion-lip[2])*dip
            key(spoon, f, (x-RADIUS*cos(angle), lane*reach, z+RADIUS*sin(angle)), (0, angle, 0))
            # Hold the cup still under the surface for the entire fill interval.
            head = RADIUS*sin(CONTACT-angle)/cos(CONTACT) if f < a else 0
            height = z-head+INTERIOR[0][1]*(1-ease(t, 7, 11)) if f < b else -2
            set_level(fill, f, height)
    camera((-3.9, 0, 9.35), 56, 55 if view == 'main' else 64)


def _sprinkle():
    paddle = herb_board()
    poses = {}
    for f in FRAMES:
        approach = ease(f, 62, 71)
        leave = ease(f, 94, 105)
        y = LANES[0]+(LANES[1]-LANES[0])*ease(f, 78, 89)
        tilt = .49*(approach-leave)
        x = TRAY-4.58-34*(1-approach+leave)
        key(paddle, f, (x, y, 9.2), (0, tilt, 0))
        poses[f] = x, y, tilt
    for i in range(24):
        row, lane = divmod(i, 6)
        piece = chive(i)
        release = 71+18*(row//2)+3*(row%2)+lane%2
        distance = 1.02+1.94*row
        offset = (lane-2.5)*.88+.18*(row%2-.5)
        for f in range(1, release+1):
            x, y, angle = poses[f]
            d = min(distance, .6*(release-f)-.31)
            key(piece, f, (x-d*cos(angle)+.27*sin(angle), y+offset, 9.2+d*sin(angle)+.27*cos(angle)),
                (0, angle, 0))
        start = piece.location.copy()
        for dt in range(1, 9):
            t = dt/8
            key(piece, release+dt, (start.x+(.84+1.14*(row%2)+.18*cos(i))*t, start.y+.14*t*sin(i),
                                    start.z+(PLATED-.1-start.z)*t*t), (1.52*t, angle*(1-t), i*.71*t))


def garnish(view):
    dipping_dish()
    forks = {i: crown(i, cooked=True) for i in RESERVE}
    for lane, start in zip(LANES, (28, 62)):
        top = _bowl(TRAY, lane, PLATED)
        ripple(top, (0, 0), start, 3.46)
    _transfer(forks, 11, 18, 17, returning=True)
    _sprinkle()
    camera((10.62, 1.1, 7.3), 54, 49 if view == 'main' else 62)
