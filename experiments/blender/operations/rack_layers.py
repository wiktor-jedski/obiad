"""Load a roaster and exchange its two meat layers without flipping either."""

from math import pi

from mathutils import Vector

from assets.cookware.platter import FLOOR, platter
from assets.cookware.roaster import SEAT, lid, roaster
from assets.ingredients.braise import jus, layers, onion_bed, seat
from assets.ingredients.ribs import HALF
from assets.utensils.grill_tongs import grill_tongs
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from effects.steam import steam
from operations.brown import LANE, PLATTER_X

PLATE = -PLATTER_X
REST = FLOOR+HALF
CLEAR = 12.8


def _position(a, b, t, duration, *, stagger=0):
    """Leave the rim vertically before moving sideways above it."""
    lift = ease(t, 0, 3)
    lower = ease(t, duration-3, duration)
    cross = ease(t, 2+abs(stagger)+stagger, duration-2-abs(stagger)+stagger)
    across = ease(t, 2+3*abs(stagger), duration-2)
    return (a[0]+(b[0]-a[0])*cross, a[1]+(b[1]-a[1])*across,
            a[2]+(CLEAR-a[2])*lift+(b[2]-CLEAR)*lower)


def _grip(tool, lane, frame, pos, *, opening=0, onions=False):
    # Stagger the paddles fore and aft in the narrow central slot. The two
    # wrists point up, leaving the hot dish's near rim completely clear.
    handle, _, jaws = tool
    x, y, z = pos
    if onions:
        # Closing the jaws extends the tips below the wrist's neutral plane.
        z += .4*(1-opening)
    key(handle, frame, (x, y-lane*1.41, z), (-pi/2, 0, 0))
    angle = .027*opening - (.071*(1-opening) if onions else 0)
    for side, jaw in zip((-1, 1), jaws):
        key(jaw, frame, rot=(0, 0, -side*angle))


def _carry(tool, lane, rack, start, duration, a, b, *, stagger=0):
    for t in range(-3, duration+4):
        f = start+t
        pos = _position(a, b, t, duration, stagger=stagger)
        if rack:
            key(rack, f, pos)
        lift = 1-ease(t, -3, -1)+ease(t, duration+1, duration+3)
        opening = 1-ease(t, -1, 0)+ease(t, duration, duration+1)
        grip = (*pos[:2], pos[2]+(CLEAR-pos[2])*lift)
        _grip(tool, lane, f, grip, opening=opening, onions=rack is None)


def _framing(plate, *, covered=False):
    # Same station for the two visits. Push in after the last transfer.
    cam = camera((PLATE/2, 0, 8), 76, 56)
    home = cam.location.copy()
    for f in range(90, 106):
        detail = ease(f, 90, 105)
        key(plate, f, (PLATE-18*detail, 0, 0))
        key(cam, f, home+Vector((-PLATE/2*detail, 0, 6*detail if covered else 0)))
        cam.data.ortho_scale = 76-(17 if covered else 25)*detail
        cam.data.keyframe_insert('ortho_scale', frame=f)


def layer_racks(view):
    dish = roaster()
    plate = platter('Browning platter', (PLATE, 0, 0))
    racks, _ = layers(dish)
    # The left lane on the searing platter contains A and C (bones up).
    # Send the front piece to the far side first, then close up the rows.
    for lane, names in ((-1, 'AB'), (1, 'CD')):
        tool = grill_tongs('Loading '+names)
        for side, label, start in ((-1, names[0], 6), (1, names[1], 64)):
            source = (PLATE+side*LANE, -lane*7.35, REST)
            _carry(tool, lane, racks[label], start, 24, source, seat(label), stagger=-3*lane)
        _grip(tool, lane, 40, (PLATE+lane*LANE, -lane*7.35, CLEAR), opening=1)
        _grip(tool, lane, 93, (PLATE+lane*LANE, 0, 27), opening=1)
        _grip(tool, lane, 98, (PLATE+lane*LANE, 0, 58), opening=1)
    # Scatter loose, nested half-rings only after both lower portions settle.
    for i, piece in enumerate(onion_bed(dish)):
        land = 46+i//3
        for f in range(land-12, land+1):
            t = (f-land+12)/12
            key(piece, f, (0, 0, 70*(1-t*t)))
    _framing(plate)


def _move_onions(bed, start, a, b, *, on_meat=False):
    for t in range(11):
        x, y, z = _position(a, b, t, 10)
        key(bed, start+t, (x, y, z-(HALF+.65 if on_meat else 5.73)))


def swap_racks(view):
    dish = roaster()
    cover = lid(dish)
    plate = platter('Resting platter', (PLATE, 0, 0))
    pool = jus(dish)
    pool.active_material = tint('#8d411b', [(5, '#a35526'), (98, '#8d411b')])
    racks, _ = layers(dish)
    bed = group('Onion layer', parent=dish)
    onion_bed(bed, roasted=True)
    for x in (-7.5, 1.5, 8):
        plume = steam(dish, x, 5, 8.9, 7, x)
        key(plume, 1, (x, 5, 2.5))
        key(plume, 9, (x, 5, 8.9))
    for f in FRAMES:
        clear = ease(f, 1, 6)
        out = ease(f, 4, 10)-ease(f, 96, 105)
        key(cover, f, (-4*clear+51*out, 4.5*clear, SEAT+11*clear))
    # Park the top pair at the back; put the onion layer on it before moving
    # the lower pair to the front. Return in the opposite order, still hot.
    for lane, bottom, top in ((-1, 'A', 'B'), (1, 'C', 'D')):
        tool = grill_tongs('Exchange '+top)
        _grip(tool, lane, 6, (PLATE+lane*LANE, 0, 56), opening=1)
        rear = (PLATE+lane*LANE, 7.35, REST)
        front = (PLATE+lane*LANE, -7.35, REST)
        _carry(tool, lane, racks[top], 13, 10, seat(top), rear)
        _carry(tool, lane, None, 31, 10, (lane*5.85, 0, 5.73),
               (PLATE+lane*5.85, 7.35, 5.58))
        _carry(tool, lane, racks[bottom], 49, 10, seat(bottom), front)
        _carry(tool, lane, racks[top], 67, 10, rear, seat(top, swapped=True))
        _carry(tool, lane, racks[bottom], 85, 10, front, seat(bottom, swapped=True))
        _grip(tool, lane, 101, (PLATE+lane*LANE, 0, 38), opening=1)
        _grip(tool, lane, 105, (PLATE+lane*LANE, 0, 57), opening=1)
    _move_onions(bed, 31, (0, 0, 5.73), (PLATE, 7.35, 5.58))
    _move_onions(bed, 67, (PLATE, 7.35, REST), (0, 0, .65+HALF), on_meat=True)
    _framing(plate, covered=True)
