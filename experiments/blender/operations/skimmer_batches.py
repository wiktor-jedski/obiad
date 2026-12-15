"""Sear one layer, lift with a perforated spoon and repeat into one bowl."""

from math import cos, sin

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware import salad_bowl
from assets.cookware.skillet import FLOOR
from assets.ingredients.tenderloin import RAW, SEARED, strip
from assets.utensils.skimmer import skimmer
from assets.utensils.transfer import transfer_board
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from effects.frying import pan_steam, sizzle
from operations.butter import butter_film
from operations.clarified_butter import fry_pan
from operations.slide import slide
from operations.tong_carry import carry

BOWL_X = 33
PAN_Y = -3.8
JUICE = '#803511'


def _position(batch, lane):
    return (batch-1)*5.55, (lane-1.5)*2.65, salad_bowl.FLOOR


def resting_beef(x=0):
    shell = salad_bowl.bowl()
    root = shell.parent
    root['wall'] = shell.name
    root.location.x = x
    for batch in range(3):
        for lane in range(4):
            meat = strip(batch*4+lane, parent=root)
            meat['body'] = meat.name
            meat['inside'] = shell.name
            meat.location = _position(batch, lane)
    return root


def _feed(release, brown, batch):
    board = transfer_board()
    poses = {}
    start = release-9 if batch else 1
    for f in range(1, release+12):
        approach = 1-ease(f, start, release-1 if batch else release)
        leave = ease(f, release+1, release+11)
        tilt = .43*(1 if batch else 1-approach)-.38*leave
        # Park the empty board left of the next loaded one, below the frame.
        x = 6.4+5*approach-25*ease(f, release+6, release+11)*(batch == 1)
        lip = Vector((x, PAN_Y-60*leave-(60+22*(batch == 2))*approach*bool(batch), 10.2))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    cuts = []
    for i in range(4):
        color = tint(SEARED, [(release+10, RAW), (brown-2, '#c98869'), (brown, SEARED)])
        meat = strip(batch*4+i, color)
        y = 1.32*(i-1.5)
        landing = (.44*cos(i*2), PAN_Y+y+(0 if batch else 1.71*i), FLOOR)
        slide(meat, poses, release, 3.2, y, .018, 0, landing, 0, clearance=2.76)
        cuts.append(meat)
    return cuts


def _station(repeating):
    pan = fry_pan(Heat.HIGH, fond=repeating)
    pool, _ = butter_film(pan)
    pool.active_material = tint(JUICE, [(1 if repeating else 58, '#dd9229' if repeating else '#fabc37'),
                                      (92, JUICE if repeating else '#dd9229')])
    pan_steam(pan, warming=not repeating)
    sizzle(pan, 1 if repeating else 45, 106, FLOOR+.13)
    return pan


def first_batch(view):
    pan = _station(False)
    cuts = _feed(35, 97, 0)
    for piece in cuts:
        piece['inside'] = pan['wall']
    # Gather the loose strips for the next shot's skimmer, moving each only
    # once its neighbour has closed the gap.
    blade = wooden_turner()
    for f in range(54, 106):
        enter, leave = 1-ease(f, 54, 68), ease(f, 93, 105)
        gap = 5.13*(1-ease(f, 69, 92))
        key(blade, f, (-39*enter**2+39*leave**2, PAN_Y+2.86+gap,
                       .62+6.34*(enter+leave)), (-.1, 0, 0))
        for i, piece in enumerate(cuts):
            y = PAN_Y+1.32*(i-1.5)+min(1.71*i, gap)
            key(piece, f, (.44*cos(i*2), y, FLOOR))
    camera((-.9, 1, 3.18), 63, 43 if view == 'main' else 56)


def _lift(spoon, start, batch, cuts):
    dest = BOWL_X+_position(batch, 0)[0]
    for subframe in range(49):
        t = subframe/2
        x, z = carry(t-6, 11, (0, FLOOR+.38), (dest, 12.22), 12.22)
        tilt = .61*ease(t, 16, 20)
        travel = ease(t, 8, 17)
        y = PAN_Y+6.53*(1-ease(t, 0, 6))+(2.18-PAN_Y)*travel+1.24*max(0, t-19)
        key(spoon, start+t, (x, y, z), (tilt, 0, 0))
        for lane, meat in enumerate(cuts):
            offset = 1.32*(lane-1.5)
            dt = t-20-lane
            if dt > 0:
                continue
            # The leading edge lifts each strip by the thickness of the spoon.
            rise = ease(t, 3.13-.84*lane, 4.08-.84*lane)
            local_y = offset-1.32*max(0, t-19)
            dx = .44*cos(lane*2)*(1-travel)
            point = (x+dx, PAN_Y+offset if t <= 6 else y+local_y*cos(tilt),
                     z-.38*(1-rise)+local_y*sin(tilt)+.026*rise)
            key(meat, start+t, point, (tilt, 0, 0))
            if dt == 0:
                target = _position(batch, lane)
                for j in range(1, 9):
                    u = j/8
                    key(meat, start+t+j, (dest, point[1]+(target[1]-point[1])*u,
                                         point[2]+(target[2]-point[2])*(.35*u+.65*u*u)),
                        (tilt*(1-u), 0, 0))
    if batch < 2:
        key(spoon, start+28, (dest-7, 9, 13.5), (0, 0, 0))
        key(spoon, start+33, (0, PAN_Y+6.53, 8.6), (0, 0, 0))
    else:
        key(spoon, 105, (dest-9, 10, 14), (0, 0, 0))


def repeat_batches(view):
    _station(True)
    salad_bowl.bowl().parent.location.x = BOWL_X
    spoon = skimmer()
    for batch, start in enumerate((1, 37, 73)):
        cuts = [strip(i) for i in range(4)] if not batch else _feed(start-18, start-1, batch)
        _lift(spoon, start, batch, cuts)
    camera((13, 1.1, 5.44), 91, 45 if view == 'main' else 61)
