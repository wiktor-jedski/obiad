"""Probe the thick centre of the meat and grip its ends for a level lift."""

from math import acos, atan2, hypot, pi

from mathutils import Vector

from assets.cookware.board import board
from assets.ingredients.pork import sausage
from assets.ingredients.split_peas import split_peas
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.thermometer import thermometer
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from effects.simmer import ripple
from operations.pea_stock import BASE, BROTH, CHOP, soup, stock_meats

LINKS = ((0, -4.17, 2.54), (0, .74, 2.54))
BACON = (0, 5.34, 3.26)
BOARD_X = 32.7


def _check_center(meat, center, start, end):
    tool, needle, hand = thermometer()
    needle['insert_into'] = meat['body']
    needle['insertion'] = [start, end]
    tool.rotation_euler = (.36, .59, 0)
    axis = tool.rotation_euler.to_matrix() @ Vector((0, 0, 1))
    for f in FRAMES:
        down = ease(f, start-7, start+9)
        up = ease(f, end-10, end+4)
        leave = 1-ease(f, start-8, start)+ease(f, end+1, end+7)
        key(tool, f, Vector(center)+axis*(5.6*(1-down+up))+Vector((0, 33*leave, 0)))
        key(hand, f, rot=(0, 0, 1.94-2.89*ease(f, start+6, end-8)))


def _transfer(tongs, item, source, target, *, half, grip, start, duration, yaw=0,
              offset=0, adding=False):
    """Close on the two ends before lifting; retract vertically before returning empty."""
    handle, _, jaws = tongs
    # The pad's inside face is 5.1 cm sideways and 18 cm down from the hinge.
    clamp = acos(half/hypot(5.1, 18))-atan2(18, 5.1)
    for f in range(start, start+duration+1):
        t = (f-start)/duration
        rise = ease(t, .17, .35) if not adding else 1
        across, lower = ease(t, 0 if adding else .33, .63), ease(t, .62, .83)
        lift = 8.67
        x = source[0]+(target[0]-source[0])*across
        y = source[1]+(target[1]-source[1])*across
        z = source[2]+(lift-source[2])*rise+(target[2]-lift)*lower
        angle = yaw*across
        key(item, f, (x, y, z-offset), (0, 0, angle))
        opening = (0 if adding else 1-ease(t, .08, .17))+ease(t, .83, .91)
        vertical = (0 if adding else 1-ease(t, 0, .086))+ease(t, .91, 1)
        key(handle, f, (x, y, z+grip+(lift+3.3-z)*vertical), (-pi/2, 0, angle))
        for jaw, sign in zip(jaws, (-1, 1)):
            key(jaw, f, rot=(0, 0, sign*(clamp-.017*opening)))


def _board(view):
    board().location.x = BOARD_X
    camera((20.1, 0, 5.63), 68, 51 if view == 'main' else 58)


def test_chop(view):
    _, surface = soup(BROTH, BASE)
    loin, _ = stock_meats(surface, releasing=True)
    split_peas(surface)
    _board(view)
    _check_center(loin, (0, CHOP[1], CHOP[2]+1.04), 10, 38)
    tongs = grill_tongs('for pork')
    key(tongs[0], 32, (-27, CHOP[1], 13.66), (-pi/2, 0, 0))
    _transfer(tongs, loin, CHOP, (BOARD_X-1.6, 0, 0), half=4.4, grip=1.69,
              start=43, duration=56, offset=BASE)
    ripple(surface, CHOP[:2], 58, 4.7)


def poach_links(surface):
    tongs = grill_tongs('for links')
    links = [sausage() for _ in LINKS]
    for i, (link, place) in enumerate(zip(links, LINKS)):
        start = 1+i*31
        # Bring each link in already clamped, from the right of the pot.
        if i:
            key(tongs[0], start-2, (36, place[1], 19))
        _transfer(tongs, link, (36, place[1], 8.67), place, half=6, grip=2.4,
                  start=start, duration=23, adding=True)
        ripple(surface, place[:2], start+17, 3.41)
    key(tongs[0], 63, (37, 0, 14.37))
    _check_center(links[1], (0, LINKS[1][1], LINKS[1][2]+2.4), 64, 99)


def lift_meats(surface, belly, view):
    _board(view)
    tongs = grill_tongs('for poached meats')
    for i, (piece, source, board_x) in enumerate(zip((sausage(), sausage(), belly),
                                                     (*LINKS, BACON), (-6.35, -1.35, 3.3))):
        start = 1+i*37
        _transfer(tongs, piece, source, (BOARD_X+board_x, 1.5, 0), half=6 if i < 2 else 4.8,
                  grip=2.4 if i < 2 else 1.69, start=start, duration=29, yaw=pi/2)
        ripple(surface, source[:2], start+8, 3.28)
