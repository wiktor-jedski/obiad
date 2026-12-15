"""Melt a measured pat into a widening film, keeping both on the pan base."""

from math import pi, sin, sqrt

from assets.ingredients.butter import GOLD, pat
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, tube
from core.timing import LAST
from effects.liquids import liquid


def melt_butter(pan, floor, radius, start=1, end=33, tbsp=1):
    volume = 14.8*tbsp
    depth = volume/(pi*radius**2)
    butter = pat(pan, (0, 0, 0), (4.1, 3.61, tbsp))
    pool = liquid(cyl('Melted butter', (0, 0, floor+depth/2), radius, depth,
                      finish('Golden butter', GOLD, .22), .02, pan, n=96))
    glints = [liquid(tube('Butter glint', arc(radius*r, a, a+.56, 0), .078, '#fff3b7', pan))
              for r, a in ((.89, .43), (.79, 2.08), (.66, 3.22), (.87, 5.13))]
    for f in range(start, LAST+1):
        if f <= end:
            solid = 1-ease(f, start, end)
            width = solid**.25
            key(butter, f, (0, 0, floor+sqrt(solid)*tbsp/2), (0, 0, .35+.16*(1-solid)))
            scale_at(butter, f, (width, width, sqrt(solid)))
            spread = sqrt(1-solid)
            scale_at(pool, f, (spread, spread, 1))
        for i, glint in enumerate(glints):
            key(glint, f, (0, 0, floor+depth+.009), (0, 0, .08*sin(i+.16*f)))
            if f <= end:
                scale_at(glint, f, (spread, spread, spread*.54))
    return pool
