"""Season and poach a whole chicken; lift clear, expose the bones and fork apart."""

from math import asin, cos, pi, sin
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.board import board
from assets.cookware.pot import STOCK_FLOOR
from assets.ingredients.poached_chicken import carcass, chicken, shred
from assets.ingredients.split_peas import bouillon
from assets.utensils.fork import fork
from assets.utensils.grill_tongs import grill_tongs
from core.camera import camera
from core.materials import tint, translucent
from core.motion import ease, hidden_at, key
from core.palette import WATER
from core.primitives import group
from core.timing import FRAMES, LAST
from effects.boil import rolling_boil
from effects.simmer import ripple
from operations.pea_stock import soup
from operations.seasoning import shake

STOCK = '#d99a37'
LEVEL = 4.77
BOARD_X = 32.5


def boil_chicken(view):
    broth = tint(WATER, [(1, WATER), (53, '#dbc25f'), (95, STOCK)])
    broth.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .19
    pot, surface = soup(broth, LEVEL, heat=Heat.TO_MEDIUM, warming=True)
    bird = chicken(pot, cooking=True)
    bird['inside'] = pot['wall']
    bird.location.z = STOCK_FLOOR
    shake(pot, [], pepper=False, level=LEVEL)
    cube = bouillon(pot)
    cube['inside'] = pot['wall']
    for f in FRAMES:
        t = ease(f, 2, 22)
        key(cube, f, (0, 7.52, 11.5-8.42*t*t-7.9*ease(f, 22, 59)))
    ripple(surface, (0, 7.52), 19, 1.27)
    rolling_boil(surface, 35, LAST, color='#f7cd83')
    camera((4.3, 0, 2.8), 46, 75 if view == 'main' else 62)


def _transfer(bird):
    tongs, _, jaws = grill_tongs('for chicken')
    for f in FRAMES:
        lift = ease(f, 9, 25)
        carry = ease(f, 25, 43)
        land = ease(f, 43, 52)
        x = BOARD_X*carry
        z = STOCK_FLOOR+(7.1-STOCK_FLOOR)*lift-7.1*land
        key(bird, f, (x, 0, z))
        away = 1-ease(f, 1, 7)+ease(f, 56, 67)
        key(tongs, f, (x, -2.13, z+2.95+9*away+62*ease(f, 60, 74)), (-pi/2, 0, 0))
        gap = 1-ease(f, 5, 9)+ease(f, 52, 56)
        angle = asin((6.43-5.1+.93*gap)/18)
        for side, jaw in zip((-1, 1), jaws):
            key(jaw, f, rot=(0, 0, -side*angle))


def _break_up(half, side, board_root):
    # The forks anchor in the meat before the two sides separate from the keel.
    tool = fork(board_root)
    for tine in tool.children:
        if tine.name.startswith('Tine'):
            tine['insert_into'] = half.name
            tine['insertion'] = [60, 79]
    for f in FRAMES:
        engage, split = ease(f, 52, 65), ease(f, 65, 78)
        pull = ease(f, 79, 97)
        key(half, f, (side*3.47*split, 0, 0))
        reach = 31*(1-engage)+33*(1-ease(f, 22, 48))
        key(tool, f, (side*(1.14+3.47*split+6.32*pull+reach), .75,
                      6.78+9*(1-engage)-5.91*ease(f, 77, 84)+5.5*ease(f, 96, 104)),
            (0, -1.02, 0 if side > 0 else pi))
    for part in half.children:
        hidden_at(part, 78, False)
        hidden_at(part, 79, True)
    # The breast tears along its grain. Spread short uneven fibres away from the ribs.
    pile = group('Forked meat', parent=board_root)
    pile['role'] = 'soft'
    rng = Random(839+side)
    for i in range(72):
        y = rng.uniform(-5.4, 5.4)
        band = i%4
        x = 5.4+1.07*band+rng.uniform(-.35, .35)
        z = (i//16)*.76
        strip = shred(pile, (0, 0, 0), i, width=rng.uniform(1, 1.64), length=rng.uniform(3.12, 4.61))
        yaw = rng.uniform(-.38, .38)
        for obj in (strip, *strip.children):
            hidden_at(obj, 78, True)
            hidden_at(obj, 79, False)
        fall = 86+i%12
        key(strip, 79, (side*x, y, z*1.72), (0, .15*sin(i), pi/2+yaw))
        key(strip, fall, (side*(x+1.18*band), y*1.32, .62*z),
            (0, 0, pi/2+yaw+.53*cos(i)))


def pull_chicken(view):
    pot, surface = soup(translucent('Chicken stock', STOCK, .19),
                        lambda f: LEVEL-4.25*ease(f, 10, 23))
    bird = chicken(pot)
    work = board()
    work.location.x = BOARD_X
    _transfer(bird)
    ripple(surface, (0, 0), 16, 8.44)
    for side, half in zip((-1, 1), bird.children):
        _break_up(half, side, work)
    bones = carcass(work)
    for part in bones.children:
        hidden_at(part, 75, True)
        hidden_at(part, 76, False)
    cam = camera((0, 0, 5), 50, 59 if view == 'main' else 71)
    start = cam.location.copy()
    for f in FRAMES:
        track = ease(f, 18, 51)
        key(cam, f, (BOARD_X*track, start.y, start.z+5.46*ease(f, 9, 25)-8*ease(f, 40, 58)))
        cam.data.ortho_scale = 50+12*(ease(f, 16, 30)-ease(f, 37, 56))
        cam.data.keyframe_insert('ortho_scale', frame=f)
