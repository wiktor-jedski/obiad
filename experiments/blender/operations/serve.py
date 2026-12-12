"""Dip an empty steel ladle, lift a portion, then pour through the low lip into a bowl."""

from math import cos, pi, radians, sin

from assets.cookware.pot import POT_R, pot
from assets.cookware.serving_bowl import FILL_PROFILE, fill_height, porcelain
from assets.utensils.ladle import EXTERIOR, INTERIOR, LIP_RADIUS, RADIUS, ladle
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import arc, cyl, group, lathe, tube
from core.timing import FRAMES, LAST
from effects.liquids import cut_liquid, horizontal_cut, liquid, set_level
from effects.steam import steam
from operations.pour import flow, tip_angles, volume

SUBMERGED, PICKUP = 12, 21


def _dip_ladle(stock, color):
    spoon = ladle()
    # Exclude stock from the cup, including the air above its contents.
    profile = [*EXTERIOR, (RADIUS+.09, LIP_RADIUS), (0, LIP_RADIUS)]
    displaced = lathe('Ladle displacement', profile, color, parent=spoon)
    cut_liquid(stock, displaced, 'DIFFERENCE')
    plane = horizontal_cut('Ladle soup', [(0, INTERIOR[0][1]), *INTERIOR, (0, 0)], color, spoon)
    return spoon, plane


def serve(view, *, color, initial_level, garnish, portion=None, vessel=pot):
    left, right = -10.2, 10.3
    pan = vessel(left)
    floor = pan['floor']+.03
    bowl = porcelain(right)
    receiving_plane = horizontal_cut('Served soup', FILL_PROFILE, color, bowl)
    pot_soup = liquid(cyl('Creamed soup', (0, 0, 0), 8.97, 1, color, parent=pan, n=96))
    spoon, ladle_plane = _dip_ladle(pot_soup, color)
    start, end, flight = 55, 87, 4
    contact = radians(2.7)
    lip = (9.17, 0, 11.46)
    angles = tip_angles(INTERIOR, start, end, contact)
    full = volume(INTERIOR, contact, 0)
    pan_surface = group('Cooked ingredients', parent=pan)
    pan_surface['inside'] = pan['wall']
    garnish(pan_surface, ladling=True)
    served = group('Served ingredients', parent=bowl)
    served['inside'] = bowl['wall']
    garnish(served, serving=True)
    # Fine inclusions are suspended within the opaque stream. Expose their shapes
    # only once deposited below the rising broth, then let them float to the top.
    for obj in served.children:
        hidden_at(obj, 71, True)
        hidden_at(obj, 72, False)
    for r, a, length in ((6.37, 3.2, .51), (4.8, 5.02, .44), (8.42, .65, .56)):
        liquid(tube('Soup glint', arc(r, a, a+length, .005), .061, '#ffe2aa', pan_surface))
    carried = portion() if portion else None
    steam(pan_surface, -4., 4.8, .26, 7., .4)
    steam(pan_surface, 3.4, 5.1, .14, 6., 2.4)
    wisps = [steam(served, x, 2.67, .38, height, phase)
             for x, height, phase in ((-2.6, 10.2, 0.), (0, 13.3, 2.3), (2.2, 9.8, 4.))]

    def bowl_height(f):
        return fill_height(full*ease(f, start+flight, end+flight))

    for f in FRAMES:
        dip, lift, carry = ease(f, 2, SUBMERGED), ease(f, PICKUP, 34), ease(f, 33, 54)
        retreat = ease(f, end+flight, LAST)
        angle = angles.get(f, contact*ease(f, 51, start) if f < start else pi/2*(1-retreat))
        x = left + RADIUS + (lip[0]-left-RADIUS)*carry - 7.8*retreat
        z = 10.1 - 5.38*dip + 6.74*lift
        key(spoon, f, (x-RADIUS*cos(angle), 0, z+RADIUS*sin(angle)), (0, angle, 0))
        pot_h = initial_level - full/(pi*POT_R**2)*ease(f, 23, 30)
        key(pot_soup, f, (0, 0, (pot_h+floor)/2))
        scale_at(pot_soup, f, (1, 1, pot_h-floor))
        key(pan_surface, f, (0, 0, pot_h))
        head = RADIUS*sin(contact-angle)/cos(contact) if f < start else 0
        # Fill below the pot surface, then carry the full scoop to the pour.
        fill = ease(f, SUBMERGED, PICKUP)
        source_h = z-head + INTERIOR[0][1]*(1-fill) if f < end else -2
        set_level(ladle_plane, f, source_h)
        level = bowl_height(f)
        set_level(receiving_plane, f, level)
        key(served, f, (0, 0, max(1.05, level-.34*(1-ease(f, 72, 81)))))
        for i, wisp in enumerate(wisps):
            scale_at(wisp, f, (1, 1, ease(f, 70+4*i, 100)))

        if carried is None:
            continue
        if f <= 60:
            sx = x-3.5 + 5.58*(1-ease(f, SUBMERGED, PICKUP+1)) + 5.7*ease(f, 53, 65)
            sz = 5.25 if f <= PICKUP else max(pot_h-.12, z-.41) + 1.04*ease(f, 53, 58)
            key(carried, f, (sx, 0, sz), (0, .18*ease(f, 58, 60), -.35))
        elif f <= 66:
            t = (f-60)/6
            sx = lip[0]+2.26 - 2.21*(1-t)**3
            sz = lip[2]+.63-(lip[2]+.63-level+.12)*t*t
            key(carried, f, (sx, 0, sz), (0, 1.23*sin(pi*t)+.18*(1-t), -.35))
        else:
            key(carried, f, (right+1.13, 0, level-.12), (0, 0, -.35))
    flow('Soup stream', color, lip, 2.2, bowl_height, 1.74, angles, flight)
    return camera((-2.5, 0, 9.21), 44, 51 if view == 'main' else 57)
