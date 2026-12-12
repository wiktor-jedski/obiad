"""Lift a full spoonful, drape it over rice and finish a single dinner plate."""

from math import cos, hypot, pi, radians, sin, sqrt, tau

from assets.cookware.plate import FLOOR, plate
from assets.cookware.pot import POT_FLOOR, POT_R, pot
from assets.ingredients.aji_toppings import black_olive, pecan
from assets.ingredients.boiled_egg import RADIUS as EGG_RADIUS
from assets.ingredients.boiled_egg import egg_quarter
from assets.ingredients.poached_chicken import shred
from assets.ingredients.potato import half_potato
from assets.ingredients.rice import cooked_rice, mound_height
from assets.utensils.ladle import INTERIOR, RADIUS
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import cyl, group, mesh
from core.timing import FRAMES
from effects.liquids import liquid, set_level
from effects.steam import steam
from operations.aji_sauce import CREAMY, FINAL_LEVEL, finished_sauce
from operations.pour import flow, tip_angles, volume
from operations.serve import PICKUP, SUBMERGED, dip_ladle

PLATE = 41.8
START, END, FLIGHT = 48, 65, 4
LIP = (PLATE-2.22, 0, 10.77)
CONTACT = radians(2.7)


def _surface_z(radius, t):
    return FLOOR+mound_height(radius)+t*(.4+1.39*max(0, 1-(radius/4.75)**2))


def _drape(dish):
    # The advancing edge follows the rice, pooling first at the back and
    # spilling over one side. Leave the loose grains visible at the front.
    n, rings = 48, 12

    def coating(t):
        yield (0, 0, _surface_z(0, t))
        for i in range(1, rings+1):
            for j in range(n):
                a = tau*j/n
                reach = 4.31+.64*sin(a)+.43*sin(4*a)+.17*sin(9*a)
                radius = i/rings*reach*sqrt(t)
                height = _surface_z(radius, t)
                edge = _surface_z(radius, 0)-.12*t
                z = height+(edge-height)*(i/rings)**18
                yield (radius*cos(a), radius*sin(a), max(FLOOR+.01, z))

    faces = [(0, 1+j, 1+(j+1)%n) for j in range(n)]
    for i in range(rings-1):
        for j in range(n):
            k, m = 1+n*i+j, 1+n*i+(j+1)%n
            faces.append((k, k+n, m+n, m))
    cover = liquid(mesh('Chicken over rice', list(coating(.002)), faces, CREAMY, parent=dish, smooth=True))
    cover.shape_key_add(name='First contact')
    begin, finish = START+FLIGHT, END+FLIGHT
    hidden_at(cover, begin-1, True)
    hidden_at(cover, begin, False)
    for f in range(begin+1, finish+1):
        shape = cover.shape_key_add(name=f'Coat {f}')
        for vert, point in zip(shape.data, coating(ease(f, begin, finish))):
            vert.co = point
        for k, weight in ((f-1, 0), (f, 1), (f+1, 0)):
            if k <= finish:
                shape.value = weight
                shape.keyframe_insert('value', frame=k)
    return lambda f: _surface_z(0, ease(f, begin, finish))


def _garnish(dish):
    def lower(piece, x, y, z, angle, at, roll=0):
        piece['body'] = piece.name
        piece['inside'] = dish['wall']
        for f in range(at-16, at+1):
            up = 1-ease(f, at-16, at)
            key(piece, f, (x+5.33*up, y, FLOOR+z+91*up), (0, roll, angle+.42*up))

    # Stagger the pairs so that their cut faces are never hidden by a moving neighbour.
    lower(half_potato(dish), -4.92, 4.69, 0, -.68, 77)
    lower(half_potato(dish), -7.52, -1.86, 0, .28, 81)
    lower(egg_quarter(dish), 7.61, -.23, EGG_RADIUS, -.28, 84, .75*pi)
    lower(egg_quarter(dish), 4.28, 6.28, EGG_RADIUS, 1.03, 87, .75*pi)
    for i, (x, y) in enumerate(((-5.41, -5.68), (-2.82, -6.94), (1.67, -7.24), (4.39, -5.96))):
        lower(black_olive(dish, (0, 0, 0)), x, y, 0, .54*cos(i*2), 90+i*4)


def _pan():
    pan = pot(0)
    sauce = liquid(cyl('Creamed soup', (0, 0, 0), POT_R-.061, 1, CREAMY, parent=pan, n=96))
    surface = group('Finished ají', parent=pan)
    for layer in finished_sauce(surface):
        for piece in layer.children:
            # Displace inclusions around the dipping cup and let them settle behind it.
            x, y, z = piece.location
            r = hypot(x, y)
            if r < 6.43:
                key(piece, 1, (x, y, z))
                key(piece, 4, (x*6.43/r, y*6.43/r, z))
                key(piece, 24, (x*6.43/r, y*6.43/r, z))
                key(piece, 40, (x, y, z))
    steam(surface, -2.13, 4.9, .12, 6.21, 1.33)
    steam(surface, 3.78, 4.66, .12, 6.53, 2.04)
    return sauce, surface


def _serving(poses, dish, level):
    shreds = group('Spooned chicken', parent=dish)
    shreds['role'] = 'soft'
    for i in range(12):
        strip = (shred(shreds, (0, 0, 0), i, width=1.09, length=3.12+.39*sin(i))
                 if i < 9 else pecan(shreds, i))
        # Visible only once covered by the stock at the end of the dip.
        for part in (strip, *strip.children):
            if part.type != 'EMPTY':
                hidden_at(part, PICKUP-1, True)
                hidden_at(part, PICKUP, False)
        angle = 2.37*i
        r = 2.96*sqrt((i+.5)/12)
        x, y = r*cos(angle), r*sin(angle)
        leave = START+1+i
        land = leave+FLIGHT
        z = level(land)-.29
        for f in range(PICKUP, leave+1):
            tip_x, height, tilt = poses[f]
            slip = ease(f, START-2, leave)
            dx, dy = (x-RADIUS)*(1-slip), y*(1-slip)
            key(strip, f, (tip_x-PLATE+dx*cos(tilt), dy, height-dx*sin(tilt)-.43+.75*slip),
                (0, tilt, angle+.67))
        for dt in range(1, FLIGHT+1):
            u = dt/FLIGHT
            key(strip, leave+dt, (LIP[0]-PLATE+2.22*(1-(1-u)**2), 0,
                                  LIP[2]+.32+(z-LIP[2]-.32)*u*u),
                (0, tilt*(1-u), angle+.67))
        for f in range(land+1, END+FLIGHT+8):
            travel = ease(f, land, land+7)
            rise = ease(f, START+FLIGHT, END+FLIGHT)
            yaw = angle+.67+travel*(.9+.43*cos(i*2.7))
            slope = .28*r*cos(yaw-angle)*travel
            key(strip, f, (x*travel, y*travel, _surface_z(r*travel, rise)-.29),
                (0, slope, yaw))


def plate_aji(view):
    pan_sauce, surface = _pan()
    spoon, mask = dip_ladle(pan_sauce, CREAMY)
    # Centre the horizontal cutting plane on the route, not on the pot;
    # the low lip travels farther than the cutter's half width.
    mask.parent = group('Ladle travel midpoint', (PLATE/2, 0, 0))
    dish = plate(PLATE, glaze='#d5ece3')
    rice = cooked_rice(dish, (0, 0, FLOOR))
    rice['body'] = rice.name
    rice['inside'] = dish['wall']
    level = _drape(dish)
    angles = tip_angles(INTERIOR, START, END, CONTACT)
    full = volume(INTERIOR, CONTACT, 0)
    poses = {}
    for f in FRAMES:
        dip, rise, carry = ease(f, 2, SUBMERGED), ease(f, PICKUP, 31), ease(f, 31, 47)
        retreat = ease(f, END+FLIGHT, 80)
        angle = angles.get(f, CONTACT*ease(f, 44, START) if f < START else pi/2*(1-retreat))
        x = RADIUS+(LIP[0]-RADIUS)*carry-37*retreat
        height = LIP[2]-5.82*(dip-rise)
        poses[f] = x, height, angle
        key(spoon, f, (x-RADIUS*cos(angle), 0, height+RADIUS*sin(angle)), (0, angle, 0))
        h = FINAL_LEVEL-full/(pi*POT_R**2)*ease(f, PICKUP+1, 29)
        key(pan_sauce, f, (0, 0, (h+POT_FLOOR)/2))
        scale_at(pan_sauce, f, (1, 1, h-POT_FLOOR))
        key(surface, f, (0, 0, h))
        head = RADIUS*sin(CONTACT-angle)/cos(CONTACT) if f < START else 0
        fill = height-head+INTERIOR[0][1]*(1-ease(f, SUBMERGED, PICKUP))
        set_level(mask, f, fill if f < END else -2)
    flow('Creamy chicken stream', CREAMY, LIP, 2.22, level, 1.88, angles, FLIGHT, ripples=False)
    _serving(poses, dish, level)
    _garnish(dish)
    cam = camera((0, 0, 6.2), 41, 52 if view == 'main' else 64)
    start = cam.location.copy()
    for f in FRAMES:
        move = ease(f, 23, 51)
        wide = ease(f, 21, 36)-ease(f, 39, 58)
        key(cam, f, ((PLATE-2.4)*move+2.4*ease(f, 70, 87), start.y, start.z-3.63*ease(f, 70, 90)))
        cam.data.ortho_scale = 41+10*move+31*wide-7*ease(f, 71, 96)
        cam.data.keyframe_insert('ortho_scale', frame=f)
