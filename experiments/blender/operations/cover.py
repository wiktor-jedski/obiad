"""Cover prepared ingredients with water. The stream and the rising stock share a clock."""

from math import radians, tau

from assets.containers.measuring_jug import DEPTH, INTERIOR, measuring_jug
from assets.cookware.pot import pot
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import arc, cyl, tube
from core.timing import FRAMES, LAST
from effects.liquids import horizontal_cut, liquid
from operations.pour import flow, tip


def pour_water(view, *, prepare, final_level):
    pan = pot(-5.3)
    prepare(pan)
    jug = measuring_jug()
    plane = horizontal_cut('Jug water', [(0, -DEPTH), *INTERIOR, (0, 0)], WATER, jug)
    start, end, flight = 21, 82, 5
    lip = (-.53, -.55, 16.65)
    angles = tip(jug, plane, INTERIOR, lip, radians(26), start, end,
                 approach=2, retreat=(end+flight, LAST), offset=8.1)

    def level(f):
        return 1.12 + (final_level-1.12)*ease(f, start+flight, end+flight)

    broth = liquid(cyl('Rising stock', (0, 0, 0), 8.965, 1,
                       translucent('Seasoned water', '#e9b55b', .35), parent=pan, n=96))
    meniscus = liquid(tube('Stock edge', arc(8.92, 0, tau, 0, 96), .065, '#ffd88b', pan))
    glints = [liquid(tube('Liquid glint', arc(r, begin, begin+span, 0), .085, '#fff0b0', pan))
              for r, begin, span in ((7.85, .9, .58), (7.94, 1.58, .25), (7.52, 3.2, .5), (6.6, 5.1, .5))]
    for f in FRAMES:
        h = level(f)
        key(broth, f, (0, 0, (h+.95)/2))
        scale_at(broth, f, (1, 1, h-.95))
        for obj in [meniscus, *glints]:
            key(obj, f, (0, 0, h+.025))
    flow('Water jet', WATER, lip, -3.1, level, 1.04, angles, flight, highlight='#b0e6f4')
    camera((.15, 0, 9.18), 46, 53 if view == 'main' else 60)
