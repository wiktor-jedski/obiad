"""Pour lumpy batter through wire cloth; retain the clumps on the screen."""

from math import atan, cos, pi, sin

from assets.cookware.batter_bowl import FILL, FLOOR, INTERIOR, RADIUS, RIM, batter_bowl
from assets.cookware.strainer import strainer, wire_height
from assets.ingredients.crepe import PLAIN
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from operations.crostini import frame_camera
from operations.pour import flow, tip


def sieve_batter(view, *, level):
    start, end = 19, 77
    bottom = RIM+3.09
    source = batter_bowl()
    mouth = (-3.54, 0, bottom+11.95)
    screen = strainer(finish('Satin stainless', '#bdd4da', .31, .44))
    receiving = batter_bowl()
    plane = horizontal_cut('Unsieved batter', FILL, PLAIN, source)
    angles = tip(source, plane, INTERIOR, mouth, atan((RIM-level)/RADIUS), start, end,
                 approach=2, retreat=(85, 104), offset=-5.15)
    carriage = group('Withdraw empty bowl')
    source.parent = carriage
    flow('Batter stream', PLAIN, mouth, 3.54, lambda f: bottom+.16, 1.57, angles, 5,
         highlight='#fff4c9', ripples=False)
    clean = horizontal_cut('Strained batter', FILL, PLAIN, receiving)

    def fill(f):
        return FLOOR+(level-FLOOR)*ease(f, start+10, end+10)

    flow('Filtered batter', PLAIN, (-.79, 0, bottom), 1.53, fill, 1.34,
         {k+5: pi/2 for k in angles}, 5, highlight='#ffecb3')
    # Sticky lumps collect around the impact site, held by the wire cloth.
    for i in range(10):
        a, r = i*2.4, .61+.49*(i%4)
        size = .29+.13*sin(i)**2
        crumb = ball('Trapped flour', (r*cos(a), r*sin(a), wire_height(r)+size*.58),
                     (size, size*1.13, size*.67), '#ffeec5', screen, (0, 0, a))
        crumb['role'] = 'soft'
        scale_at(crumb, start+6+5*i, (0,)*3)
        scale_at(crumb, start+9+5*i, (1,)*3)
    pool = liquid(ball('Straining pool', (0, 0, .14), (2.53, 2.53, .25), PLAIN, screen))
    cam = camera((-4, 0, 13), 50)
    for f in FRAMES:
        set_level(clean, f, fill(f))
        amount = ease(f, start+5, start+13)-ease(f, end-1, end+6)
        scale_at(pool, f, (amount, amount, amount))
        key(carriage, f, (-25*ease(f, 84, 105), 0, 0))
        key(screen, f, (32*ease(f, 88, 105), 0, bottom+1.4*ease(f, 85, 98)))
        close = ease(f, 90, 105)
        frame_camera(cam, f, (-4.2*(1-close), 0, 16.95-12.95*close), 60-29*close,
                     (45 if view == 'main' else 55)+9*close)
