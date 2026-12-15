"""Remove an orange jacket in curved flaps; squeeze a fresh lemon over food."""

from math import cos, pi, sin, tau

from assets.cookware.board import board
from assets.ingredients.citrus import RADIUS, WIDTH, lemon_half, orange_bite
from assets.ingredients.peels import skin
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball
from effects.liquids import liquid
from operations.crostini import frame_camera
from operations.cut import draw
from operations.peel import _release


def squeeze_lemon(target, start, end):
    x, y, z = target
    half = lemon_half()
    duration = end-start
    for f in range(start-9, end+10):
        away = 1-ease(f, start-9, start)+ease(f, end, end+9)
        pinch = sin(pi*min(1, max(0, (f-start)/duration)))
        key(half, f, (x-27*away, y+1.55, z+9.1+12*away), (-1.6+.55*pinch, 0, 0))
        scale_at(half, f, (1-.42*pinch, 1+.08*pinch, 1-.08*pinch))
    for i, frame in enumerate(range(start+2, end-1)):
        bead = liquid(ball('Lemon juice', (0, 0, 0), (.17, .17, .46), '#fff4a8'))
        for dt in range(7):
            t = dt/6
            key(bead, frame+dt, (x+.65*sin(4*i)*(1+t), y+.49*cos(i), z+6.53*(1-t*t)))
            scale_at(bead, frame+dt, (sin(pi*t)**.4,)*3)


def _unwrap(index):
    def surface(t, s, phase=0):
        a, b = (.5+index+s)*tau/8, pi*(.004+.992*t)
        r = (RADIUS+.28)*sin(b)
        x, y, z = -10.6+r*cos(a), 2+r*sin(a), RADIUS+.39+(RADIUS+.28)*cos(b)
        pull = ease(phase, t*.54, .46+t*.54)
        # The flaps curl away from the core and come to rest down the left edge.
        tx = -16.3+index*.47+s*2.35*sin(b)
        ty = -3.2+8.8*t+index*.59
        tz = .17+.14*index+1.26*s*s+1.25*cos(b)**6
        return (x+(tx-x)*pull+3*cos(a)*sin(pi*pull), y+(ty-y)*pull+3*sin(a)*sin(pi*pull),
                z+(tz-z)*pull+3.46*sin(pi*pull))

    rind, uv = skin('Orange peel', None, ('#f7760c', '#d65708', '#ff9123'), surface)
    rind.modifiers['Skin thickness'].thickness = .23
    _release(rind, uv, 2+3*index, 15, surface)


def cut_orange(view):
    board()
    for i in range(8):
        _unwrap((6+i)%8)
    tool = knife()
    hits = [(63+i*11, 1.65+(i-1.5)*WIDTH, 11) for i in range(4)]
    draw(tool, hits, 5.86)
    key(tool, 1, (46, 1, 6.46))
    key(tool, 45, (46, 1, 6.46))
    for side in (-1, 1):
        for outer in (0, 1):
            for i in range(5):
                piece = orange_bite(i)
                for f in range(32, 60):
                    move = ease(f, 32, 45)
                    part = ease(f, 45, 52)
                    flip = ease(f, 52, 59)
                    angle = (side-1)*pi/4+side*outer*pi/2*(1-flip)
                    x = -10.6+8.99*move+side*(.015+(.12+outer*3.47)*part)
                    y = 2-.35*move+(i-2)*WIDTH
                    z = RADIUS+.39*(1-move)-RADIUS*flip+1.01*outer*sin(flip*pi)
                    key(piece, f, (x, y, z), (0, angle, 0))
                hit = hits[min(i, 3)][0]
                key(piece, hit, (x, y, z))
                gap = 4-i
                fan = (.43+.31*outer) if side < 0 else (.74+.63*outer)
                key(piece, hit+7, (x+gap*side*fan, y-gap*1.72, z))
    cam = camera((0, 0, 3), 46)
    for f in range(1, 60):
        t = ease(f, 25, 55)
        frame_camera(cam, f, (-10.6+11*t, 1-t, 2.45+.49*t), 22+25*t,
                     (43 if view == 'main' else 61)-8*t, 10*t)
