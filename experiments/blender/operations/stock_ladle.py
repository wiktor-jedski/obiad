"""Keep a pot of stock at a bare simmer while feeding a second pan."""

from math import cos, pi, sin

from assets.appliances.hob import Heat, hob
from assets.cookware.pot import POT_FLOOR, pot
from assets.utensils.sauce_ladle import EXTERIOR, INTERIOR, LIP_RADIUS, ladle
from assets.utensils.sauce_ladle import RADIUS as CUP
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, group, lathe, tube
from core.timing import FRAMES
from effects.liquids import cut_liquid, horizontal_cut, liquid, set_level
from effects.simmer import simmer
from effects.steam import steam
from operations.pan_ingredients import STOCK
from operations.pour import flow, tip_angles, volume

RADIUS = 8.96
AREA = pi*RADIUS**2
CONTACT = .046
DOSE = volume(INTERIOR, CONTACT, 0)


def stock(pan, amount, *, warming=False):
    broth = liquid(cyl('Hot stock', (0, 0, 0), RADIUS, 1, STOCK, parent=pan, n=96))
    surface = liquid(group('Stock surface', parent=pan))
    for r, a in ((7.87, .92), (7.64, 2.45), (8.11, 3.91), (7.22, 5.65)):
        tube('Stock glint', arc(r, a, a+.46, .018), .066, '#ffe4a3', surface)
    wisps = [steam(surface, x, 4.65, .05, 7.65, x) for x in (-4.2, .5, 3.81)]
    for f in FRAMES:
        depth = amount(f)/AREA
        key(broth, f, (0, 0, POT_FLOOR+depth/2))
        scale_at(broth, f, (1, 1, depth))
        key(surface, f, (0, 0, POT_FLOOR+depth))
        if warming:
            for i, plume in enumerate(wisps):
                scale_at(plume, f, (ease(f, 24+5*i, 62+8*i),)*3)
    bubbles = group('Initial simmer', parent=surface)
    if warming:
        scale_at(bubbles, 44, (0,)*3)
        scale_at(bubbles, 58, (1,)*3)
    simmer(bubbles, gentle=True)
    return broth


def bring_to_simmer(view):
    pan = pot(0)
    hob(pan, Heat.TO_MEDIUM_LOW)
    stock(pan, lambda f: 1040, warming=True)
    camera((4.63, -.8, 4.21), 38, 48 if view == 'main' else 68)


def ladle_stock(pan, lip, level, *, repeats=2, initial_ml=1040):
    """Dip and fill below the stock line, lift clear, then turn around the cup's lip."""
    starts = [1+49*i for i in range(repeats)]

    def amount(f):
        return initial_ml-DOSE*sum(ease(f, start+10, start+15) for start in starts)

    broth = stock(pan, amount)
    spoon = ladle()
    displacement = lathe('Cup displacement', [*EXTERIOR, (3.92, LIP_RADIUS), (0, LIP_RADIUS)],
                         STOCK, parent=spoon)
    cut_liquid(broth, displacement, 'DIFFERENCE')
    fill = horizontal_cut('Carried stock', [(0, INTERIOR[0][1]), *INTERIOR, (0, 0)], STOCK, spoon)
    left = pan.location.x
    for start in starts:
        depth = amount(start)/AREA
        immersion = POT_FLOOR+depth-min(.29, depth+EXTERIOR[0][1]-.08)
        # Cup floor and rim must both clear the vessel at the lowest level.
        assert immersion+EXTERIOR[0][1] > POT_FLOOR+.05
        assert immersion+LIP_RADIUS < POT_FLOOR+amount(start+10)/AREA
        a, b = start+23, start+35
        angles = tip_angles(INTERIOR, a, b, CONTACT)
        flow('Broth stream', STOCK, lip, 2.67, level, .95, angles, 4)
        for f in range(start, start+50):
            t = f-start
            dip = ease(t, 0, 7)-ease(t, 10, 16)
            travel = ease(t, 15, 23)-ease(t, 38, 49)
            tilt = angles.get(f, CONTACT*ease(t, 20, 23) if f < a else pi/2*(1-ease(t, 36, 44)))
            x = left+CUP+(lip[0]-left-CUP)*travel
            y = lip[1]*travel
            z = lip[2]+(immersion-lip[2])*dip
            key(spoon, f, (x-CUP*cos(tilt), y, z+CUP*sin(tilt)), (0, tilt, 0))
            head = CUP*sin(CONTACT-tilt)/cos(CONTACT) if f < a else 0
            height = z-head+INTERIOR[0][1]*(1-ease(t, 7, 10)) if f < b else -2
            set_level(fill, f, height)
