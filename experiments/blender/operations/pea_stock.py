"""Heat split peas and pork, stir under a fitted lid, and remove rising foam."""

from math import pi

from assets.appliances.hob import Heat, hob
from assets.cookware.glass_lid import SEAT, glass_lid
from assets.cookware.pot import POT_R, stockpot
from assets.cookware.saucer import saucer
from assets.ingredients.pork import belly, chop
from assets.ingredients.split_peas import bouillon, split_peas
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES, LAST
from effects.boil import foam, rolling_boil
from effects.liquids import liquid
from effects.simmer import ripple
from effects.steam import steam
from operations.spoon_work import stir

STOCK = '#c9bc56'
BROTH = '#adac43'
PUREE = '#9baf46'
BASE = 4.86
COOKED = 5.22
CHOP = (0, -2.13, BASE-1.42)
BELLY = (0, 4.27, BASE-1.74)


def soup(color, level, *, heat=None, warming=False, covered=None):
    """The level can move with additions or withdrawals; all glints follow it."""
    pot_body = stockpot(0)
    if heat:
        hob(pot_body, heat)
    floor = pot_body['floor']+.03
    surface = group('Pea soup surface', parent=pot_body)
    stock = liquid(cyl('Pea soup', (0, 0, 0), POT_R-.035, 1, color, parent=pot_body, n=96))
    for radius, angle in ((7.86, 2.67), (8.46, 4.23), (7.14, 5.58)):
        liquid(tube('Soup glint', arc(radius, angle, angle+.42, .015), .064, '#efe594', surface))
    for f in FRAMES:
        height = level(f) if callable(level) else level
        key(stock, f, (0, 0, (height+floor)/2))
        scale_at(stock, f, (1, 1, height-floor))
        key(surface, f, (0, 0, height))
    for i, x in enumerate((-4.33, .6, 4.16)):
        wisp = steam(surface, x, 4.93, .12, 6.84+i*.83, i*2.33)
        for f in (1, 14, 26, 43, 61, 76, 86, LAST):
            size = ease(f, 11, 64) if warming else .78
            if covered:
                size *= 1-covered(f)
            scale_at(wisp, f, (size,)*3)
    return pot_body, surface


def stock_meats(surface, *, cooked=True, releasing=False):
    loin = chop(surface, cooked=cooked)
    bacon = belly(surface, cooked=cooked)
    loin.location = (CHOP[0], CHOP[1], CHOP[2]-BASE)
    bacon.location = (BELLY[0], BELLY[1], BELLY[2]-BASE)
    if not releasing:
        loin['inside'] = surface.parent['wall']
    bacon['inside'] = surface.parent['wall']
    return loin, bacon


def boil_stock(view):
    color = tint(WATER, [(1, WATER), (43, '#bccc77'), (77, STOCK)])
    _, surface = soup(color, BASE, heat=Heat.TO_MEDIUM, warming=True)
    stock_meats(surface, cooked=False)
    split_peas(surface)
    stock_cube = bouillon(surface)
    for f in FRAMES:
        key(stock_cube, f, (6.6, 0, -.75-1.51*ease(f, 26, 62)))
    rolling_boil(surface, 43, LAST)
    camera((4.65, 0, .48), 45, 50)


def _cover(covering):
    lid = glass_lid()
    for f in FRAMES:
        t = 1-ease(f, 57, 91) if covering else ease(f, 1, 31)
        # Lift the skirt vertically clear of the rim before sliding it away.
        slide = ease(t, .21, 1)
        key(lid, f, (-34*slide, 0, SEAT+6.6*t), (0, -.61*slide, 0))


def simmer_covered(view):
    color = tint(STOCK, [(14, STOCK), (81, BROTH)])
    _, surface = soup(color, BASE, heat=Heat.TO_LOW, covered=lambda f: ease(f, 70, 91))
    meats = stock_meats(surface)
    peas = split_peas(surface)
    rolling_boil(surface, -10, 29)
    spoon = stir(surface, 17, 48)
    spoon.parent = group('Withdraw before covering')
    key(spoon.parent, 55, (0, 0, 0))
    key(spoon.parent, 75, (34, 0, 0))
    # The spoon pushes the heavy cuts beneath the surface on its first pass.
    for item in (*meats, *peas):
        x, y, z = item.location
        depth = BASE+z if item in meats else .05
        for f in FRAMES:
            dip = ease(f, 8, 15)-ease(f, 55, 74)
            # The current draws the split peas inward as the meat sinks.
            radius = 1 if item in meats else 1-.058*(ease(f, 12, 31)-ease(f, 38, 54))
            key(item, f, (radius*x, radius*y, z-depth*dip))
    _cover(True)
    camera((3.36, 0, 1.18), 48, 52)


def skim(view):
    _, surface = soup(BROTH, BASE, covered=lambda f: 1-ease(f, 3, 23))
    stock_meats(surface)
    split_peas(surface)
    _cover(False)
    tray = 18.7
    saucer((tray, 0, 0))
    spoon = tasting_spoon()
    froth = foam(surface)
    x, y = -6.55, .05
    ripple(surface, (x, y), 49, 2.24)
    for f in FRAMES:
        reach = ease(f, 8, 36)
        dip = ease(f, 24, 43)
        up = ease(f, 47, 60)
        carry = ease(f, 59, 81)
        lower = ease(f, 80, 90)
        tip = ease(f, 87, 96)
        withdraw = ease(f, 97, LAST)
        px = x+30*(1-reach)+(tray+1.87-x)*carry
        pz = BASE+5.33-5.62*dip+5.28*up-6.64*lower+3.1*withdraw
        key(spoon, f, (px, y, pz), (0, -pi*.45*(tip-withdraw), .86-.57*carry))
        key(froth, f, (x+(tray+1.87-x)*carry-1.87*tip, y,
                       -.14*ease(f, 43, 47)+4.96*up-6.64*lower-2.53*tip))
    camera((8.14, 0, 3.17), 49, 53)
