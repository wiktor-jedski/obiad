"""Tip drained handfuls over the smoked meats, fold gently, then plate the lifted portion."""

from math import cos, pi, sin, sqrt, tau

from mathutils import Matrix, Vector

from assets.appliances.hob import Heat
from assets.cookware import plate
from assets.cookware.basket import RADIUS
from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.cookware.pasta_pot import HEIGHT, WIRE, colander
from assets.ingredients.sauerkraut import COOKED, heap
from assets.ingredients.square_pasta import squares
from assets.utensils.serving_skimmer import serving_skimmer
from assets.utensils.slotted_turner import THICKNESS
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.steam import steam
from operations.boil_squares import _position, drained_sites
from operations.crostini import frame_camera
from operations.preheat import skillet_hob
from operations.sauerkraut_stock import _insert, _sites
from operations.skillet_decant import pot_film, reserved
from operations.smoked_skillet import season_food
from operations.spice_mix import add_spoonful
from operations.stir_fry import sweep
from operations.tong_carry import carry

# Food near the rear of the well is turned up onto the final spoonful.
TURN = 3.43
SPOON = 3.38
PLATE = 37


def _tip(basket, radius, height, first, last):
    """Keep the handle axis transverse to the pour. Sweep the low lip across the pot."""
    axis = group('Invert draining basket')
    basket.parent = axis
    basket.rotation_euler.z = pi/2
    track = {}
    for f in range(1, last+18):
        reach, leave = ease(f, 1, first), ease(f, last+2, last+17)
        tilt = 1.94*reach+.52*ease(f, first, last)-1.51*leave
        rot = Matrix.Rotation(-tilt, 3, 'Y')
        lip = Vector((-5.1+14.28*ease(f, first, last)+7*(1-reach)+74*leave, 0, 15.26))
        centre = lip-rot @ Vector((-radius, 0, height))
        centre.z += (height+1.6)*(1-ease(f, 1, first*.63))
        key(axis, f, centre, (0, -tilt, 0))
        track[f] = centre, rot, tilt
    return track


def _unload(piece, track, radius, height, first, release, start, end, yaw):
    x, y = start
    for f in range(1, release+1):
        origin, rot, tilt = track[f]
        # Slide down the grid before the load moves up the inside of the screen.
        slide = ease(f, first*.34, release-6)
        pour = ease(f, release-7, release)
        lane = y*(1-.17*slide)
        lip = -sqrt((radius-2.27)**2-lane*lane)
        q = x+(lip-x)*slide
        pos = origin+rot @ Vector((q, lane, (height+2.38)*pour))
        key(piece, f, pos, (0, -tilt, yaw))
    for dt in range(1, 10):
        t = dt/9
        landing = pos.lerp(Vector(end), t)
        landing.z = pos.z+(end[2]-pos.z)*t*t
        key(piece, release+dt, landing, (0, -tilt*(1-t), yaw+.42*t))


def _kraut(adding):
    if adding:
        track = _tip(_insert(), RADIUS, 5.57, 18, 45)
    pieces = []
    for i, (x, y) in enumerate(_sites()):
        obj = heap(None, radius=2.19, height=2.66, seed=70+i, palette=COOKED)
        loc = (1.51*x, 1.48*y, FLOOR+.13)
        obj.shape_key_add(name='Squeezed')
        loose = obj.shape_key_add(name='Loosen the cabbage')
        for vertex in loose.data:
            u, v, h = vertex.co
            a = 1.28*h+.6*u+2.39*i
            vertex.co = (1.49*u+.49*cos(a), 1.17*v+.57*sin(a),
                         h*(.63+.21*sin(a+v)+.23*cos(i*2.7)))
        if adding:
            _unload(obj, track, RADIUS, 5.57, 18, 18+round(i*1.5), (.88*x, .88*y), loc, i*1.81)
            loose.value = 0
            loose.keyframe_insert('value', frame=27+round(i*1.5))
            loose.value = 1
            loose.keyframe_insert('value', frame=80+i)
        else:
            loose.value = 1
            obj.location = loc
            obj.rotation_euler.z = i*1.81+.42
        pieces.append(obj)
    return pieces


def _swirl(parts, adding, start, amount, *, separate=False):
    for i, piece in enumerate(parts):
        x, y, z = piece.location
        yaw = piece.rotation_euler.z
        turn = amount(i)
        for f in range(start, 99) if adding else (98,):
            progress = ease(f, start, 98)
            t = turn*progress
            u, v, spin, lift = x, y, yaw+t, 0
            if separate:
                # The blade folds the centre into the cabbage. The edges stay on the pan.
                u += (x*.11+.11*sin(i*3.1))*progress
                v += (.38+.87*sin(.72*x+.51)+.38*cos(.65*x+t))*progress
                spin += .32*cos(1.38*i)*progress
                lift = (.012+(.57+.41*sin(2.39*i))*(1-ease(u*u+v*v, 49, 72)))*progress
            pos = u*cos(t)-v*sin(t), u*sin(t)+v*cos(t), z+lift
            if adding:
                key(piece, f, pos, (0, 0, spin))
            else:
                piece.location = pos
                piece.rotation_euler.z = spin


def _mixture(*, frying=False):
    pot = dutch_oven()
    skillet_hob(pot, Heat.MEDIUM)
    pot_film(pot)
    vegetables = reserved(meat=False)
    meats = reserved(meat=True)
    cabbage = _kraut(frying)
    _swirl(meats, frying, 60, lambda _: TURN, separate=True)
    _swirl(vegetables, frying, 60, lambda i: TURN*(.76+.18*sin(2.4*i)))
    _swirl(cabbage, frying, 60, lambda i: TURN*(1.17+.12*cos(3.43*i)))
    pan_steam(pot, warming=False)
    if frying:
        _stir(60, 98, 4.12)
        sizzle(pot, 15, 105, .86)
    return pot, meats, vegetables, cabbage


def _stir(start, end, turn, *, angle=0):
    raised = group('Bring in turner')
    key(raised, start-16, (0, 40, 0))
    key(raised, start-7, (0, 0, 0))
    sweep(raised, start, end, turn, angle=angle, depth=3.24)
    key(raised, end+4, (0, 0, 0))
    key(raised, end+9, (0, 28, 8))


def fry_kraut(view):
    _mixture(frying=True)
    cam = camera((0, 0, 0), 67)
    for f in FRAMES:
        t = ease(f, 48, 69)
        frame_camera(cam, f, (6*(1-t), 0, 13-7*t), 69-14*t,
                     (40 if view == 'main' else 53)+10*t, 5)


def season_kraut(view):
    pot, meats, veg, cabbage = _mixture()
    # Drop the paprika on the raised cabbage, away from the salt and pepper.
    site = (4, 4.5)
    season_food(pot, meats+veg+cabbage, FLOOR, duration=12, starts=(16, 49), clearance=8,
                reserve=[(*site, 4.27)])
    add_spoonful(pot, 'Sweet paprika', '#ce3315', *site, 92, 2.98, 122, powder=True)
    camera((4.8, 0, 5.86), 56, 48 if view == 'main' else 64, 5)


def _pasta():
    track = _tip(colander(), WIRE, HEIGHT, 13, 30)
    sites = sorted(_position(i, x, y, 105)[:2] for i, (x, y) in enumerate(drained_sites()))
    patches = []
    for i, (x, y) in enumerate(sites):
        obj = squares(None, i, count=8)
        z = 2.92 if x*x+y*y < 40 else 1.49
        _unload(obj, track, WIRE, HEIGHT, 13, 13+round(i*17/23), (x, y), (x*1.24, y*1.24, z), i*.71)
        patches.append(obj)
    return patches


def _fold(meats, veg, cabbage, pasta):
    # The paddle turns up the portion on the far side onto the bed of noodles.
    _stir(45, 59, 2*pi-TURN, angle=TURN+pi/2)
    load = []
    for obj in meats:
        x, y, z = obj.location
        yaw = obj.rotation_euler.z
        u, v = x*cos(TURN)+y*sin(TURN), y*cos(TURN)-x*sin(TURN)
        picked = abs(u) < 4.5 and 1 < v < 9.42
        if picked:
            load.append(obj)
            # Gather the outer pieces onto the spoon, at different depths in the pasta.
            width = .9-.19*ease(v, 6, 9)
            end = Vector((width*u, 4.65+.76*(v-5), SPOON+1.53+.42*sin(u+1.7*v)))
        else:
            end = Vector((u, v, FLOOR+.012))
        start = Vector((u, v, z))
        for f in range(45, 60):
            angle = (2*pi-TURN)*ease(f, 45, 59)
            pos = start.lerp(end, ease(f, 49, 59))
            key(obj, f, Matrix.Rotation(TURN+angle, 3, 'Z') @ pos, (0, 0, yaw+angle))
    for items, n, z in ((cabbage, 4, SPOON+.21), (pasta, 10, SPOON+.22), (veg[:36], 7, SPOON+.85),
                        (veg[36:], 3, SPOON+1.81)):
        for i, obj in enumerate(items):
            start = obj.location.copy()
            yaw = obj.rotation_euler.z
            if i < n:
                # Centre a fan of each ingredient on the slotted spoon's pickup area.
                a = i*tau/n+.44*n
                radius = 3.78
                height = z
                if items is pasta:
                    a = i*tau/8+.79
                    if i >= 8:
                        radius = 1.38
                        a = (i-8)*pi+.2
                    height += .36*(1+sin(i*2.39)) if i < 8 else 1.15
                end = Vector((radius*cos(a), 4.65+.65*radius*sin(a), height))
                load.append(obj)
            else:
                end = Matrix.Rotation(1.63+.27*sin(i), 3, 'Z') @ start
            for f in range(45, 60):
                t = ease(f, 45, 59)
                pos = start.lerp(end, t)
                key(obj, f, pos, (0, 0, yaw+1.71*t))
    return load


def _serve(load):
    dish = plate.plate(PLATE, glaze='#ebf3ee')
    key(dish, 70, (76, 0, 0))
    key(dish, 83, (PLATE, 0, 0))
    tool = serving_skimmer()
    key(tool, 63, (0, -61, 17.38))
    for f in range(65, 106):
        engage = ease(f, 65, 71)
        scoop = ease(f, 71, 76)
        x, z = carry(f-76, 17, (0, SPOON), (PLATE, 2.84), 12.98)
        pull = ease(f, 92, 101)
        y = 8.86*scoop-4.65*ease(f, 81, 89)-12.3*pull
        key(tool, f, (x, y-44*ease(f, 99, 105), z+14*(1-engage)+6*ease(f, 100, 105)))
    for obj in load:
        start = obj.location.copy()
        yaw = obj.rotation_euler.z
        for f in range(68, 106):
            x, z = carry(f-76, 17, (0, SPOON), (PLATE, 2.84), 12.98)
            slide = ease(f, 81, 89)
            land = ease(f, 94+(7-start.y)*.65, 101+(7-start.y)*.65)
            # The serving slides diagonally off the open nose as the skimmer turns.
            turn = .68*ease(f, 95, 103)
            u = start.x*(1+.34*land)
            v = (start.y-4.65*slide)*(1+.42*land)
            key(obj, f, (x+u*cos(turn)-v*sin(turn), u*sin(turn)+v*cos(turn),
                         z+start.z-SPOON+(plate.FLOOR-2.84-THICKNESS)*land),
                (0, 0, yaw+turn))
    for i in (-1, 0, 1):
        plume = steam(dish, 3.6*i, 1.98, 1.81, 6.2, 3*i)
        scale_at(plume, 91, (0,)*3)
        scale_at(plume, 102, (1,)*3)


def fold_serve(view):
    _, meats, veg, cabbage = _mixture()
    pasta = _pasta()
    _serve(_fold(meats, veg, cabbage, pasta))
    cam = camera((0, 0, 0), 78)
    for f in FRAMES:
        fold = ease(f, 32, 48)
        carry_plate = ease(f, 69, 84)
        close = ease(f, 88, 105)
        frame_camera(cam, f, (7-7*fold+18*carry_plate+20.5*close, 0, 16-10*fold+4*carry_plate-8*close),
                     83-24*fold+26*carry_plate-(47.5 if view == 'main' else 42)*close,
                     (39 if view == 'main' else 52)+14*fold-9*carry_plate+6*close, 4)
