"""Transfer separated yolks; whisk in hot water; work two grated cheeses in with a fork."""

from math import cos, sin, tau

from mathutils import Euler, Vector

from assets.cookware.batter_bowl import FLOOR, RADIUS, batter_bowl
from assets.cookware.dipping_dish import dipping_dish
from assets.ingredients.aji_toppings import parmesan
from assets.ingredients.custard import streak
from assets.utensils.fork import fork
from assets.utensils.transfer import grain_scoop
from assets.utensils.whisk import whisk
from core.camera import camera
from core.materials import finish, mat, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, cyl
from core.timing import FRAMES
from effects.liquids import liquid
from operations.crostini import frame_camera
from operations.pasta_water import half_cup
from operations.slide import slide
from operations.whisk import dissolved, stir_phase

BEATEN = 1.74
MIXED = 2.56
YOLK = '#ff9909'
CUSTARD = '#ffc132'
SAUCE = '#ffd36e'


def _pool(bowl, color, level, start):
    pool = liquid(cyl('Yolk sauce', (0, 0, 0), RADIUS-.06, 1, color, .09, bowl, n=96))
    for f in FRAMES:
        h = level(f)-FLOOR
        key(pool, f, (0, 0, FLOOR+h/2))
        r = 1 if not start else ease(f, start, start+19)**.5
        scale_at(pool, f, (r, r, h))
    return pool


def _streaks(bowl, level, start, color):
    for i in range(7):
        shade = '#fff6db' if i%2 else YOLK
        band = streak(bowl, i, tint(shade, [(start+18, shade), (94, color)]))
        for f in range(start, 97):
            phase = stir_phase(f-15)*(.86-.03*i)
            grow = ease(f, start, start+14)*(1-ease(f, 80, 96))
            key(band, f, (0, 0, level(f)+.015+.004*i), (0, 0, phase+(i%2)*2.91-.63*i))
            scale_at(band, f, (grow, grow, 1))
        dissolved(band, 96)


def _yolks(bowl):
    source = dipping_dish()
    shade = finish('Separated yolk', YOLK, .17)
    for f in range(1, 41):
        tilt = 1.21*ease(f, 1, 19)-1.1*ease(f, 24, 40)
        lip = Vector((-3-24*ease(f, 23, 40), 0, 10.1))
        pose = Euler((0, tilt, 0)).to_matrix()
        key(source, f, lip-pose @ Vector((7.87, 0, 2.45)), (0, tilt, 0))
    for i, (x, y) in enumerate(((3.3, -2.35), (3.3, 2.35), (0, 0), (-3.3, -2.35), (-3.3, 2.35))):
        yolk = liquid(ball('Separated yolk', (0, 0, 0), (1.84, 1.77, 1.29), shade, bowl))
        fall = 10+3*i
        for f in range(1, fall+1):
            tilt = 1.21*ease(f, 1, 19)
            turn = Euler((0, tilt, 0)).to_matrix()
            t = ease(f, 2+i*3, fall)
            climb = ease(t, .57, 1)
            p = Vector((x+(8.43-x)*t, y, 1.78+1.98*climb))
            launch = Vector((-3, 0, 10.1))+turn @ (p-Vector((7.87, 0, 2.45)))
            key(yolk, f, launch)
        land = Vector(((3.45, 3.45, .05, -3.48, -3.48)[i], y*1.12, FLOOR+1.29))
        for dt in range(1, 9):
            t = dt/8
            pos = launch.lerp(land, t)
            pos.z = launch.z+(land.z-launch.z)*t*t
            key(yolk, fall+dt, pos)
        for f in range(37, 61):
            u = ease(f, 38+i, 55+i)
            key(yolk, f, land*(1-.39*u), (0, 0, 2*u))
            scale_at(yolk, f, (1+.67*u, 1-.34*u, 1-u))
        dissolved(yolk, 60)


def temper(view):
    bowl = batter_bowl()
    _yolks(bowl)
    tool = whisk()

    def level(f):
        return FLOOR+.5*ease(f, 38, 57)+(BEATEN-FLOOR-.5)*ease(f, 50, 93)

    _pool(bowl, tint(YOLK, [(50, YOLK), (91, CUSTARD)]), level, 38)
    _streaks(bowl, level, 45, CUSTARD)
    half_cup((4.92, .63, 13.68), level, 45, 88)
    cam = camera((0, 0, 5), 43)
    for f in FRAMES:
        a = stir_phase(f-19)+2.42
        down = ease(f, 23, 40)
        key(tool, f, (-1.24+2.42*cos(a), 2.38*sin(a), 1.14+49*(1-down)+6*ease(f, 94, 105)),
            (.1*sin(a), -.32+.092*cos(a), .076*sin(a)))
        close = ease(f, 30, 48)
        frame_camera(cam, f, (-4.65+8.66*close, 0, 8.67-1.42*close), 46-7*close,
                     (49 if view == 'main' else 64)+5*close, 3)


def _gratings(side):
    scoop = grain_scoop()
    poses = {}
    for f in range(1, 57):
        tilt = .72*ease(f, 1, 31)-.62*ease(f, 37, 54)
        lip = Vector((3.41+22*ease(f, 35, 56), side*3.67, 10.77))
        poses[f] = lip, tilt
        key(scoop, f, lip, (0, -tilt, 0))
    for i in range(20):
        lane, j = divmod(i, 5)
        curl = parmesan(None, i)
        curl['role'] = 'soft'
        if side < 0:
            for piece in curl.children:
                piece.active_material = mat('#ffe29b' if i%2 else '#ffefc0')
        ring = .95+lane*1.58
        angle = side*(.33+j*.61)
        end = Vector((ring*cos(angle), ring*sin(angle), BEATEN-.05))
        release = 13+4*j+lane
        slide(curl, poses, release, 1.12+1.63*j, 1.37*(lane-1.5),
              .11, 0, end, angle, .84)
        for f in range(45, 94):
            turn = ease(f, 45, 92)
            t = ease(f, 49+j*2, 77+lane*4)
            a = angle+turn*(6.73-.52*lane)
            key(curl, f, (ring*cos(a), ring*sin(a), BEATEN-.05+t*.11), (0, 0, a))
            scale_at(curl, f, (1-.4*t, 1-.42*t, 1-t))
        for part in curl.children:
            hidden_at(part, 92, False)
            hidden_at(part, 93, True)


def mix_cheeses(view):
    bowl = batter_bowl()

    def level(f):
        return BEATEN+(MIXED-BEATEN)*ease(f, 48, 86)

    _pool(bowl, tint(CUSTARD, [(45, CUSTARD), (88, SAUCE)]), level, 0)
    _streaks(bowl, level, 51, SAUCE)
    for side in (-1, 1):
        _gratings(side)
    tool = fork()
    cam = camera((0, 0, 6), 41)
    for f in FRAMES:
        a = tau*2.39*ease(f, 47, 98)
        dip = ease(f, 35, 51)
        lift = ease(f, 96, 105)
        key(tool, f, (3.1*cos(a), 3.17*sin(a), .94+49*(1-dip)+3*lift), (0, -1.13, 2.92+.19*cos(a)))
        close = ease(f, 40, 61)
        frame_camera(cam, f, (4.11-5.67*close, 0, 8.3-1.65*close+.92*lift), 42.5-6.5*close,
                     56 if view == 'main' else 67, -4)
