"""Peel loose onion skins by hand or draw a swivel peeler along a row of roots."""

from math import cos, pi, sin, tau

from assets.cookware.board import board
from assets.ingredients.garlic import clove, surface
from assets.ingredients.peels import (
    CARROT,
    CELERIAC,
    COPPER,
    ONION_R,
    POTATO,
    onion,
    skin,
)
from assets.utensils.peeler import peeler
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import LAST


def _release(sheet, uv, start, duration, position):
    """Interpolate adjacent poses instead of adding several deformations together."""
    sheet.shape_key_add(name='Attached')
    for i in range(1, duration+1):
        frame = start+i
        pose = sheet.shape_key_add(name=f'Peel {i}')
        for vertex, (t, s) in zip(pose.data, uv):
            vertex.co = position(t, s, i/duration)
        pose.value = 0
        pose.keyframe_insert(data_path='value', frame=frame-1)
        pose.value = 1
        pose.keyframe_insert(data_path='value', frame=frame)
        if i < duration:
            pose.value = 0
            pose.keyframe_insert(data_path='value', frame=frame+1)


def _paper(body, angle, start, duration):
    def position(t, s, phase=0.):
        # Lift the outer skin from the neck down, turning out one tapered flap at a time.
        a = pi*(.004+.973*t)
        opened = ease(phase, t*.58, .42+t*.58)
        r = (ONION_R+.095)*sin(a)
        x = r*cos(s*pi/4)
        y = r*sin(s*pi/4)
        z = max(.08, ONION_R+(ONION_R+.095)*cos(a))
        if t < .09:
            z += .84*(1-t/.09)
        curl = .5+.5*cos(start*2.7)
        reach = 3.64+(6.5-2*curl)*(1-t)
        if cos(angle)*body.location.x < 0:
            reach -= (4.1-1.6*curl)*(1-t)*cos(angle)**2
        x += (reach-x)*opened + 1.6*sin(pi*opened)
        y += (sin(a*3+angle)*.33+s*.64+1.4*cos(start)*(1-t))*opened
        z += (.09+.6*s*s+(.5+2.7*curl)*(1-t)**6+.12*sin(5*a)**2-z)*opened + .82*sin(opened*pi)
        return x*cos(angle)-y*sin(angle), x*sin(angle)+y*cos(angle), z

    sheet, uv = skin('Onion skin', body, COPPER, position)
    _release(sheet, uv, start, duration, position)


def peel_onion_skin(body, start=3, stagger=4, duration=21):
    """Unwrap eight overlapping flaps in sequence, starting on the cook's side."""
    side = -1 if body.location.x < 0 else 1
    for i in range(8):
        _paper(body, side*(i+.5)*pi/4-pi/2, start+stagger*i, duration)


def _garlic_paper(body, side, start, duration):
    def position(t, s, phase=0.):
        x, y, z = surface(t, (.5+s)*pi/2, .055)
        unfold = ease(phase, t*.49, t*.49+.51)
        x += .41*sin(4*t+side)*unfold
        y += (2.84+.51*t-1.32*s-y)*unfold
        z += 1.01*sin(pi*unfold)+(.11+.42*s**2+.43*t**7-z)*unfold
        return x, side*y, z

    paper, uv = skin('Garlic paper', body, ('#cc8c82', '#f4d0b8', '#ac6d60'), position)
    _release(paper, uv, start, duration, position)


def peel_aromatics(view, *, bulbs=1, cloves=0):
    """Peel the bulbs first, then open the two paper flaps on each clove."""
    board()
    for i in range(bulbs):
        x = (i-(bulbs-1)/2)*13.4
        bulb = onion(x, 3.64 if cloves else 0)
        if cloves:
            peel_onion_skin(bulb, 3+i*19, stagger=2, duration=16)
        else:
            peel_onion_skin(bulb, 3, stagger=7, duration=39)
    if cloves:
        first = 41+10*(bulbs-1) if bulbs else 3
        span = (LAST-4-first)/(cloves+.4)
        for i in range(cloves):
            root = group('Garlic clove', (6.2*(i-(cloves-1)/2), -8.13 if bulbs else 0, 0))
            clove(root)
            for side in (-1, 1):
                start = first+round((i+(.36 if side > 0 else 0))*span)
                _garlic_paper(root, side, start, round(span))
    width = 43 if bulbs == 2 else 37 if bulbs else 19
    camera((0, -.62 if bulbs else 0, 1.04), width, 54 if view == 'main' else 68, 3)


def peel_onions(view):
    board()
    for side, first in ((-1, 3), (1, 43)):
        peel_onion_skin(onion(side*6.7, 0), first)
    camera((0, 0, 1.95), 45, 50 if view == 'main' else 68)


def _ribbon(body, root, side, start, duration):
    def position(t, s, phase=0.):
        # Draw the free length forward in a loop; leave the uncut end on the root.
        a = (side+s)*pi/2
        x, y, z = root.surface(.002+t*.996, a, .065)
        z = max(.08, z)
        free = ease(phase, .72*t, .72*t+.28)
        skew = sin(side*4.4+body.location.x)
        angle = tau*((.91+.25*skew)*t+.12*side)
        target_x = side*(.47*root.radius+.7)+s*root.radius*.55+skew*(1.9*t-.95)
        target_y = -root.length*.5-3.54+(1.15+.46*t)*cos(angle)+1.4*skew
        target_z = .09+(1.02+.46*t)*(1+sin(angle))+.31*s*s
        lift = (root.radius+.4)*sin(free*pi)
        x += (target_x-x)*free
        y += (target_y-y)*free
        z += (target_z-z)*free+lift
        return x, y, z

    sheet, uv = skin('Vegetable peel', body, root.shades, position)
    _release(sheet, uv, start, duration, position)


def peel_roots(view, *, row=((CARROT, -14), (CARROT, -8.67), (POTATO, -1.32), (CELERIAC, 9.16))):
    board()
    tool = peeler()
    stride = (LAST-9)//len(row)
    stroke = round(stride*.625)
    for column, (root, x) in enumerate(row):
        body = root.peeled(x, 2.45)
        start = 6+column*stride
        for side in (-1.5, -.5, .5, 1.5):
            _ribbon(body, root, side, start, round(.875*stride))
        key(tool, start-round(stride/6), (x, 6.55, 10.1), (.24, 0, -.99))
        for i in range(2*stroke+1):
            t = .065+.87*i/(2*stroke)
            # Support the full blade thickness on the steep ends of each vegetable.
            _, z, y = root.cross_section(t)
            edge = t-.006 if root.taper else t+max(-.006, min(.006, .5-t))
            crown = root.cross_section(edge)[0]
            angle = -.31+.25*t
            key(tool, start+i/2, (x, body.location.y+y, z+crown+.092), (angle, 0, 0))
        key(tool, start+round(.75*stride), (x, -2.8, 10.7), (.14, 0, -.36))
    key(tool, 101, (16, 5, 9.75), (.74, 0, 0))
    key(tool, LAST, (16, 5.6, .05), (1.044, 0, 0))
    camera((0, 0, 4.2), 49, 51 if view == 'main' else 64, 5)
