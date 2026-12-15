"""Hydrate flour in stages or emulsify eggs before working in the flour."""

from math import cos, pi, sin
from random import Random

from assets.containers.measuring_jug import DEPTH, INTERIOR, measuring_jug
from assets.containers.measuring_jug import RADIUS as JUG_RADIUS
from assets.cookware.batter_bowl import RADIUS, batter_bowl
from assets.ingredients.crepe import PLAIN
from assets.ingredients.custard import raw_egg
from assets.ingredients.flour import flour_clumps, flour_mound
from assets.ingredients.pasta_dough import flour, mass
from assets.utensils.whisk import whisk
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, set_level
from operations.crepe_batter import batter, marble
from operations.crostini import frame_camera
from operations.dry_teaspoon import season_by_spoon
from operations.pastry import shape_poses
from operations.pour import flow, tip, volume
from operations.whisk import dissolved, stir_phase

MILK = '#fffdf1'
EGG_MILK = '#ffe4a0'
FLOUR_MILK = '#f9ebce'


def measured_pour(level, ml, shade, start, end, *, y=0, width=.97, clear_back=False):
    # The contact angle is not linear in the volume below a half-full jug.
    low, high = 0, pi/2
    for _ in range(18):
        angle = (low+high)/2
        if volume(INTERIOR, angle, 0) > ml:
            low = angle
        else:
            high = angle
    jug = measuring_jug()
    plane = horizontal_cut('Measured liquid', [(0, -DEPTH), *INTERIOR, (0, 0)], shade, jug)
    lip = (5.58, y, 17.45)
    angles = tip(jug, plane, INTERIOR, lip, angle, start, end, offset=4.18,
                 approach=start-8, retreat=(end+5, 105))
    # In a small pour the bottom is already exposed before contact.
    # Preserve the volume during the approach, including that dry wedge.
    for f in range(1, start):
        tilt = angle*ease(f, start-8, start)
        if not tilt:
            head = DEPTH-ml/(pi*JUG_RADIUS**2)
        else:
            low, high = 0, DEPTH
            for _ in range(16):
                head = (low+high)/2
                if volume(INTERIOR, tilt, head) > ml:
                    low = head
                else:
                    high = head
        set_level(plane, f, lip[2]-head)
    flow('Water jet' if shade == WATER else 'Milk jet', shade, lip, -3.1, level, width,
         angles, 5, highlight='#b0e6f4' if shade == WATER else '#ffffff')
    jug.parent = group('Bring measure alongside')
    for f in FRAMES:
        incoming = 1-ease(f, start-16, start-6) if start > 20 else 0
        outgoing = ease(f, end+4, end+15)
        # Stage a second measure in a separate lane behind the spoon.
        back = 12*(incoming+ease(f, end+1, end+11)) if clear_back else 0
        key(jug.parent, f, (29*(incoming+outgoing), back, 0))


def break_eggs(surface, phase, positions, first, *, spacing=9):
    for i, (x, y) in enumerate(positions):
        white, yolk = raw_egg(surface)
        hit = first+i*spacing
        for f in range(hit, hit+17):
            t = ease(f, hit, hit+16)
            a = .72*(phase(f)-phase(hit))
            cx, cy = (x*cos(a)-y*sin(a))*(1-.38*t), (y*cos(a)+x*sin(a))*(1-.38*t)
            key(white, f, (cx, cy, -.122), (0, 0, a))
            scale_at(white, f, (.81, .81, 1-t))
            key(yolk, f, (cx, cy, .17-.28*t), (0, 0, a))
            scale_at(yolk, f, (1-.61*t, 1+.43*t, 1-t))
        dissolved(white, hit+16)
        dissolved(yolk, hit+16)


def _whisk(first, end, *, offset=0, pause=None, depth=1.12):
    tool = whisk()
    delay = first > 20

    def phase(f):
        elapsed, duration = f-first, end-first
        if pause:
            left, right = pause
            elapsed -= max(0, min(f, right)-left)
            duration -= right-left
        return stir_phase(14+80*elapsed/duration)

    for f in FRAMES:
        a = phase(f)
        # If a measure is already over the bowl, bring the whisk in from
        # the opposite side and lower it only after the loops clear the rim.
        enter = 1-ease(f, first-16, first-6) if delay else 0
        up = 1-ease(f, first-(6 if delay else 12), first+2)+ease(f, end-4, 105)
        tilt = -.34 if offset else .39
        if delay and not offset:
            tilt -= .62*(1-ease(f, first, first+16))
        x = offset+2.8*cos(a)-32*enter
        key(tool, f, (x, 3.36*sin(a), depth+(8.98-depth)*up+.079*sin(3*a)),
            (.086+.07*sin(a), tilt-.16*cos(a), .09*sin(a)))
    return phase


def _salt(bowl, release, level=None, *, bed=None):
    # Keep each row in release order, spreading the crystals in three
    # distinct lanes towards the near side of the bowl.
    spots = [(.24+1.23*(i%3)+.29*sin(4.72*i), -3.92+.84*(i//3)+.17*cos(3.21*i), level)
             for i in range(12)]
    if bed is not None:
        # Rest each crystal on the sloping dry surface until the first pour.
        upper = bed[:, 1:32].reshape(-1, 3)
        xs, ys, zs = upper.T
        spots = [(x, y, zs[((xs-x)**2+(ys-y)**2).argmin()]+.08) for x, y, _ in spots]
    # Salt dissolves on contact with a liquid; a dry bed holds it longer.
    season_by_spoon(bowl, spots, release, dissolve=release+(21 if bed is not None else 17))


def dry_flour(bowl, phase, *, base, start, end, offset=0):
    # A full bed of flour slumps into the liquid. Damp lumps are drawn around
    # the bowl and under the surface on subsequent passes of the whisk.
    rng = Random(35)
    mound = flour_mound(bowl, rng)
    mound.location = (-1.84, .89+offset, base+2.36)
    powder = mound.active_material

    def bed(f):
        t = ease(f, start, end)
        grid = flour(stir=sin(pi*t), angle=phase(f), wet=.51*t)
        grid[:, :, :2] *= (.67-.095*offset)*(1-.32*t)
        grid[:, :, 1] += offset
        grid[:, :, 2] = base-.31+(grid[:, :, 2]-.93)*(.89-.8*t)
        return grid

    initial = bed(start)
    body = mass('Wheat flour', initial, powder)
    body['role'] = 'soft'
    body.parent = bowl
    shape_poses(body, range(start, end+1, 2), bed, 'Hydrate')
    for f in range(start, end+1):
        t = ease(f, start, end)
        a = phase(f)*.51
        key(mound, f, (-1.84*cos(a), offset+.89-1.84*sin(a), base+2.36-2.61*t))
        scale_at(mound, f, (1-.64*t, 1-.64*t, 1-t))
    dissolved(mound, end)
    dissolved(body, end)
    for crumb, x, y, size in flour_clumps(bowl, powder, rng):
        finish = end+rng.randint(2, 14)
        for f in range(start, finish+1, 2):
            t = ease(f, start, finish)
            a = .66*(phase(f)-phase(start))
            z = base+1.78+(size-.19)*2+.37*sin(x)-2.01*t
            key(crumb, f, (x*cos(a)-y*sin(a), y*cos(a)+x*sin(a)+offset*(1-t), z), (0, 0, a))
        dissolved(crumb, finish)
    return initial


def whisk_eggs(view, *, level, water_ml=0):
    bowl = batter_bowl()
    first = 41 if water_ml else 16
    before, after = (MILK, EGG_MILK) if water_ml else (FLOUR_MILK, PLAIN)
    color = tint(before, [(first, before), (89, after)])

    def height(f):
        return level-water_ml/(pi*RADIUS**2)*(1-ease(f, 15, 41))

    surface = batter(bowl, color, height)
    phase = _whisk(first, 93, depth=max(1.12, level-3.57))
    break_eggs(surface, phase, ((3.14, .92), (-3.14, -.92)), first)
    marble(surface, phase, ('#ff9b14', MILK), after, first, 93)
    if water_ml:
        measured_pour(height, water_ml, WATER, 10, 36, y=-1.85)
    cam = camera((0, 0, 5), 33)
    for f in FRAMES:
        wide = 1-ease(f, 44, 60) if water_ml else 0
        frame_camera(cam, f, (1.45+3*wide, 0, 6.5+1.86*wide), 35.6+8.4*wide,
                     61 if view == 'main' else 70)


def whisk_flour(view, *, level):
    bowl = batter_bowl()
    phase = _whisk(14, 96, offset=-1.9, pause=(62, 84))
    surface = batter(bowl, tint(EGG_MILK, [(13, EGG_MILK), (56, PLAIN)]),
                     lambda f: 3.88+(level-3.88)*ease(f, 14, 52))
    dry_flour(bowl, phase, base=3.88, start=14, end=50)
    marble(surface, phase, ('#fff6dd', '#d99951'), PLAIN, 14, 99)
    _salt(bowl, 73, level)
    camera((.21, 0, 5.92), 35.8, 61 if view == 'main' else 72)


def hydrate_flour(view, *, level, milk_ml, water_ml):
    bowl = batter_bowl()
    phase = _whisk(32, 98, offset=-1.9)

    def height(f):
        return 2.45+(level-2.45)*(.49*ease(f, 33, 54)+.51*ease(f, 71, 92))

    # Before contact the entire base is dry flour. The pale liquid first
    # emerges around its edge and wicks inwards from the pouring side.
    color = tint('#eed9b0', [(33, '#eed9b0'), (43, MILK), (90, FLOUR_MILK)])
    surface = batter(bowl, color, height)
    bed = dry_flour(bowl, phase, base=2.45, start=28, end=74)
    _salt(bowl, 10, bed=bed)
    measured_pour(height, milk_ml, MILK, 28, 49, y=3.12, width=1.32, clear_back=True)
    measured_pour(height, water_ml, WATER, 66, 87, y=-1.38, width=1.22)
    marble(surface, phase, ('#efce93', '#fffdf8'), FLOUR_MILK, 29, 100)
    cam = camera((0, 0, 5), 33)
    for f in FRAMES:
        wide = ease(f, 9, 26)-ease(f, 93, 105)
        frame_camera(cam, f, (1.7+2.2*wide, 0, 5.67+3.46*wide), 39+9*wide, 58 if view == 'main' else 69)
