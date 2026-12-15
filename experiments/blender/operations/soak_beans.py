"""Rehydrate in a lift-out basket, drain it and tip only the spent water away."""

from math import atan, cos, pi, sin, tau

from assets.cookware.basket import basket
from assets.cookware.pot import INTERIOR, POT_R, RIM, pot
from assets.fixtures.drain import drain
from assets.fixtures.faucet import faucet
from assets.ingredients.black_beans import HEIGHT, beans, layer
from core.camera import camera
from core.materials import finish, translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import arc, cyl, tube
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import horizontal_cut, liquid, set_level
from effects.rinse_water import tap_jet
from operations.pour import flow, tip_angles

SEAT = .96
WET = 5.31
SPENT = 3.48


def _soaking_pot(*, dry):
    pan = pot(0)
    pan.rotation_euler.z = pi/2
    insert = basket()
    insert.location.z = SEAT
    stack = (p for j in range(4) for p in layer(8 if j < 3 else 7, base=j*HEIGHT, angle=.13*j))
    seeds = beans(insert, stack, hydrate=dry)
    seeds['body'] = seeds.name
    if dry:
        seeds['inside'] = pan['wall']
    return pan, insert


def soak(view):
    pan, insert = _soaking_pot(dry=True)
    pan.location.x = insert.location.x = 3.4
    _, lever = faucet(finish('Mixer steel', '#b6c8ca', .28, .54))
    for f, angle in ((1, .31), (11, .99), (49, .99), (59, .31)):
        key(lever, f, rot=(0, angle, 0))

    def level(f):
        return .54+5.25*ease(f, 15, 60)-.48*ease(f, 60, 100)

    jet = translucent('Cool tap water', WATER, .72)
    tap_jet(jet, lambda f: max(3.66, level(f)), start=8, stop=54)
    water = translucent('Soaking water', WATER, .34)
    column = liquid(cyl('Bean bath', (0, 0, 0), 8.95, 1, water, parent=pan, n=96))
    for f in FRAMES:
        z = level(f)
        key(column, f, (0, 0, (z+.53)/2))
        scale_at(column, f, (1, 1, z-.53))
    for i, t in enumerate((16, 29, 42, 51)):
        ripple = liquid(tube('Tap ripple', arc(1, i, 5+i, 0), .043, '#bdebf4'))
        for f in range(t, t+17):
            r = (f-t)/16
            key(ripple, f, (0, .36, max(3.75, level(f))+.03))
            scale_at(ripple, f, (3*r, 3*r, sin(pi*r)) if f < t+16 else (0,)*3)
    camera((1.53, 0, 4.85), 38, 40 if view == 'main' else 55, 6)


def drain_beans(view):
    pan, insert = _soaking_pot(dry=False)
    water = translucent('Spent water', WATER, .34)
    plane = horizontal_cut('Soaking water', [(0, pan['floor']), *INTERIOR, (0, RIM)], water, pan)
    heights = {}
    for f in FRAMES:
        x = -20*ease(f, 31, 56)
        z = SEAT+9*ease(f, 3, 32)-SEAT*ease(f, 53, 65)-8.71*ease(f, 56, 71)
        heights[f] = x, z
        key(insert, f, (x, 0, z))
    for i in range(8):
        a = i*tau/8
        track = {f: (x+5*cos(a), 5*sin(a), z-.21) for f, (x, z) in heights.items()}
        runoff(track, 17+i, 35+i)
    # Low lip faces +X. Keep the two pot handles perpendicular to the stream.
    drain((18.5, 0, -2))
    start, end = 61, 90
    contact = atan((RIM-SPENT)/POT_R)
    angles = tip_angles([(r, z-RIM) for r, z in INTERIOR], start, end, contact)
    lip = (15, 0, 8.6)
    for f in FRAMES:
        lift = ease(f, 43, start)
        lower = ease(f, end+4, 105)
        a = angles.get(f, contact*lift if f < start else pi/2*(1-lower))
        lx, _, lz = lip
        lx = POT_R+(lx-POT_R)*(lift-lower)
        lz = RIM+(lz-RIM)*(lift-lower)
        key(pan, f, (lx-POT_R*cos(a)-RIM*sin(a), 0, lz+POT_R*sin(a)-RIM*cos(a)),
            (a, 0, pi/2))
        head = (RIM-SPENT)*cos(a)-POT_R*sin(a) if f < start else 0
        set_level(plane, f, lz-head+(WET-SPENT)*(1-ease(f, 7, 22)) if f < end else -2)
    flow('Spent stream', '#82a5d6', lip, 3.5, lambda f: -2, 1.08, angles, 5,
         highlight='#b4d9f6', ripples=False)
    cam = camera((0, 0, 6), 49, 32 if view == 'main' else 47)
    cam.data.keyframe_insert('ortho_scale', frame=17)
    cam.data.ortho_scale = 62
    cam.data.keyframe_insert('ortho_scale', frame=52)
