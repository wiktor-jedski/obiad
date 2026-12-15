"""Draw one cup of cooking water. Pour half now and the other half later."""

from math import atan, cos, pi, sin

from assets.containers.dry_measure import DEPTH, FLOOR, HEIGHT, WIDTH, dry_measure
from assets.ingredients.spaghetti import portion
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import box, group
from core.timing import FRAMES
from effects.liquids import CUTTER_HALF_HEIGHT, cut_liquid, liquid, set_level
from effects.steam import steam
from operations.pour import flow
from operations.spaghetti import COOKED, FLOAT, NEST, kettle, peas

STARCH = '#95d0dd'
RIM = HEIGHT+FLOOR
TAKEN = .5


def _measure():
    cup = dry_measure((0, 0, 0))
    water = translucent('Starchy cooking water', STARCH, .81)
    fluid = liquid(box('Reserved water', (0, 0, FLOOR+HEIGHT/2),
                       (WIDTH-.01, DEPTH-.01, HEIGHT), water, parent=cup))
    plane = box('Cup level', (0, 0, 0), (72, 42, CUTTER_HALF_HEIGHT*2), STARCH)
    cut_liquid(fluid, plane, 'INTERSECT')
    return cup, plane


def reserve(view):
    def level(f):
        return COOKED-TAKEN*ease(f, 40, 54)

    pan, _, _ = kettle(level, stop=82)
    food = group('Make space for the measure')
    nest = portion(food, (0, 0, 0), radius=NEST, grams=450, height=5.1)
    peas(food, COOKED-FLOAT-.12)
    seeds = [(s, s.location.copy()) for s in food.children if s != nest]
    cup, plane = _measure()
    # The cup is facing inwards; neither handle can catch on the colander rim.
    empty = box('Displaced water', (0, 0, RIM/2), (WIDTH+.06, DEPTH+.06, RIM+.02), STARCH, parent=cup)
    cut_liquid(next(o for o in pan.children if o.name == 'Boiling water'), empty, 'DIFFERENCE')
    steam_root = group('Hot measure', parent=cup)
    steam(steam_root, .8, -.73, RIM, 5, 1.4)
    for f in FRAMES:
        space = ease(f, 3, 21)-ease(f, 53, 78)
        key(food, f, (-3.15*space, 0, FLOAT+level(f)-COOKED))
        scale_at(nest, f, (1-.34*space, 1, 1))
        for seed, (sx, sy, sz) in seeds:
            side = 2.26*space if sx > 0 and abs(sy) < 1 else 0
            key(seed, f, (sx*(1-.34*space), sy+side, sz))
        dip = ease(f, 5, 29)
        pickup = ease(f, 40, 61)
        move = ease(f, 60, 84)
        x = 6.94+16.45*move
        base = 13.41-15.31*dip+14.25*pickup-21.9*ease(f, 83, 102)
        key(cup, f, (x, 0, base), (0, 0, pi*(1-move)))
        set_level(plane, f, base+FLOOR-.03+(HEIGHT+.03)*ease(f, 28, 40))
        scale_at(steam_root, f, (1, 1, ease(f, 40, 59)))
    camera((7.5, 0, 5.1), 62, 48 if view == 'main' else 65, -5)


def half_cup(lip, level, first, last, *, remaining=False):
    """For a rectangular cup the second half is a triangular prism at the lip."""
    cup, plane = _measure()
    angles = {}
    x, y, z = lip
    for f in FRAMES:
        reach, leave = ease(f, first-14, first), ease(f, last, last+12)
        amount = ease(f, first, last)
        if remaining:
            angle = atan(HEIGHT/(WIDTH*max(1e-5, 1-amount)))*(reach-leave)
        else:
            angle = atan(HEIGHT*amount/WIDTH)*(1-leave)
        dx = 36*(1-reach)+30*leave
        # Place the low edge at the jet. In retreat the half cup remains level.
        base = z+.5*WIDTH*sin(angle)-RIM*cos(angle)
        key(cup, f, (x+dx+.5*WIDTH*cos(angle)+RIM*sin(angle), y, base), (0, -angle, 0))
        water = z
        if (remaining and f < first) or (not remaining and f > last):
            water = z-.5*(HEIGHT*cos(angle)-WIDTH*sin(angle))
        elif remaining and f >= last:
            water = z-HEIGHT-WIDTH
        set_level(plane, f, water)
        if first <= f <= last:
            angles[f] = angle
    flow('Pasta water stream', STARCH, lip, -2.76, level, .55, angles, 5,
         highlight='#e6feff', ripples=not remaining)
