"""Draw spinach, eggs and dry ingredients under a moving immersion blender."""

from math import cos, pi, sin, tau

from assets.cookware.batter_bowl import RADIUS, batter_bowl
from assets.ingredients.baby_spinach import leaf
from assets.ingredients.crepe import PLAIN, SPINACH
from assets.ingredients.seasoning import salt_crystal
from assets.utensils.immersion_blender import immersion_blender
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from core.palette import WATER
from core.primitives import ball
from core.timing import FRAMES
from effects.boil import vortex
from operations.crepe_batter import aerate, batter, gelatin, marble
from operations.crostini import frame_camera
from operations.spice_mix import add_spoonful
from operations.whisk import dissolved
from operations.whisk_batter import MILK, break_eggs, dry_flour, measured_pour

PUREE = '#55933f'


def _pulse(surface, view, start, *, angle=0):
    tool = immersion_blender()
    cam = camera((3, 0, 8), 42)

    def phase(f):
        return angle+1.6*tau*ease(f, start, 92)

    def center(f):
        return 2.26*cos(phase(f)), 2.26*sin(phase(f))

    vortex(surface, start, 93, center)
    for f in FRAMES:
        x, y = center(f)
        plunge = ease(f, start-16, start+2)-ease(f, 86, 104)
        approach = 1-ease(f, start-25, start-15) if start > 25 else 0
        lift = 1-plunge
        # Approach opposite the last measure; keep the motor on the left
        # of its spout until the jug is clear.
        side = 1-2*(1-ease(f, start, start+12)) if start > 25 else 1
        key(tool, f, (x-28*approach, y, 1.12+8.07*lift+.06*sin(.49*f)*plunge),
            (0, side*(.102+.46*lift), 0))
        # A left-hand approach swings out over the back of the bowl on
        # withdrawal. Widen again to keep the speed selector in view.
        wide = 1-ease(f, start-6, start+5)
        if start > 25:
            wide += ease(f, 86, 104)
        frame_camera(cam, f, (2.43+2.17*wide, 0, 7.72+1.51*wide), 39.5+5*wide,
                     61 if view == 'main' else 72)
    return phase


def _pinch(surface, x, y, first):
    for i in range(10):
        r = .3+.51*(i/10)
        salt = salt_crystal(surface, (x+r*cos(2.4*i), y+r*sin(2.4*i), .085), i)
        salt.scale = (.69,)*3
        key(salt, first, salt.location)
        key(salt, first+10, (x-.7, y+.7, -.45))
        dissolved(salt, first+11)


def blend_cream(view, *, level):
    bowl = batter_bowl()
    surface = batter(bowl, tint(MILK, [(24, MILK), (57, '#ffcb57'), (87, PLAIN)]), lambda f: level)
    phase = _pulse(surface, view, 23, angle=.8)
    eggs = [(3*cos(a), 3*sin(a)) for a in (.8, .8+pi/2, .8+pi, .8+1.5*pi)]
    break_eggs(surface, phase, eggs, 23, spacing=11)
    marble(surface, phase, ('#ff9b14', MILK), PLAIN, 24, 94)
    _pinch(surface, -4.92, 0, 34)
    powder = ball('Powdered gelatin', (.7, .33, .05), (1.42, 1.24, .81), '#ddab5f', surface)
    key(powder, 21, powder.location)
    key(powder, 39, (.21, 1.14, -.86))
    dissolved(powder, 40)
    gelatin(surface, phase, 23, 93)


def blend_spinach(view, *, milk_ml, level):
    bowl = batter_bowl()
    milk = .61+milk_ml/(pi*RADIUS**2)
    color = tint(MILK, [(22, MILK), (51, '#a3c96e'), (85, PUREE)])
    surface = batter(bowl, color, lambda f: milk+(level-milk)*ease(f, 20, 84))
    phase = _pulse(surface, view, 21)
    for i in range(18):
        layer, lane = divmod(i, 6)
        a = tau*lane/6+.36*layer
        blade = leaf(bowl, (0, 0, 0), i)
        blade['role'] = 'soft'
        hit = 19+3*i
        for f in range(18, hit+16):
            t = ease(f, hit, hit+15)
            # Surface current carries the tips around the bell. Once under
            # the rim, they fold inward and disappear below the opaque milk.
            theta = a+.49*phase(f)+.88*t
            r = 3.78+.21*layer-2.37*t
            z = (milk-.13+.42*layer)*(1-t)+.88*t
            key(blade, f, (r*cos(theta), r*sin(theta), z), (-.12*sin(pi*t), 0, theta+.08*sin(i)))
        for part in blade.children:
            dissolved(part, hit+15)
    marble(surface, phase, ('#3f7d36', '#dbed9e'), PUREE, 23, 92)


def blend_green(view, *, water_ml, level):
    bowl = batter_bowl()

    def height(f):
        water = water_ml/(pi*RADIUS**2)
        return 3.03+water*ease(f, 34, 49)+(level-3.03-water)*ease(f, 52, 83)

    surface = batter(bowl, tint(PUREE, [(49, PUREE), (91, SPINACH)]), height)
    phase = _pulse(surface, view, 55, angle=-2.35)
    dry_flour(bowl, phase, base=3.03, start=54, end=80, offset=2.17)
    break_eggs(surface, phase, ((-2.94, -2.91), (2.94, -2.91)), 55, spacing=7)
    _pinch(surface, -5.68, -.76, 51)
    # The sweet variation uses one tablespoon of vanilla sugar.
    add_spoonful(bowl, 'Vanilla sugar', '#fff8db', 0, -5.15, 10, 3.05, 54, powder=True)
    measured_pour(height, water_ml, WATER, 29, 44, y=3.36, width=.74)
    marble(surface, phase, ('#f8eab9', '#428236', '#ffb537'), SPINACH, 55, 94)
    aerate(surface, beat=75)
