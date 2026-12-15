"""Return the browned meat, scatter beans, and add two bay leaves and vinegar."""

from math import cos, pi, sin, tan

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.board import HALF_DEPTH, board
from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.ingredients.black_beans import beans
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.ribs import HALF
from assets.utensils.transfer import grain_scoop
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from operations.chilli_soffritto import soffritto
from operations.crostini import frame_camera
from operations.preheat import skillet_hob
from operations.render_fat import strips
from operations.sear_batches import meats
from operations.slide import slide
from operations.spice_mix import pour_tablespoon

BASE = FLOOR+.6
BACON = BASE+2*HALF
SEEDS = BACON+.8
COVER = SEEDS+1.06
RACK_Y = 3.63


def _lip(f):
    return -13.1+.82*(f-1), 15.1, .24*ease(f, 1, 10)


def _withdraw_board():
    carrier = board()
    for f in range(1, 54):
        y, z, angle = _lip(f)
        key(carrier, f, (0, y+HALF_DEPTH*cos(angle)+30*ease(f, 36, 53),
                         z+HALF_DEPTH*sin(angle)), (angle, 0, 0))


def _return(piece, name, x, y, z, adding):
    if not adding:
        piece.location = x, y, z
        return
    release = {'link': 10, 'shoulder': 16, 'rack': 31}[name]
    for f in range(1, release+1):
        lip, height, angle = _lip(f)
        # The board sweeps back; sliding food clears its low edge front first.
        pos_y = y+1.1*(1-ease(f, 1, release))
        # The board's raised carving groove stands .047 cm proud.
        h = height+(pos_y-lip)*tan(angle)+.049
        key(piece, f, (x, pos_y, h), (angle, 0, 0))
    for f in range(release+1, release+11):
        t = (f-release)/10
        key(piece, f, (x, y, h+(z-h)*t*t), (angle*(1-t), 0, 0))


def roast_cuts(pan, *, adding):
    if adding:
        _withdraw_board()
    plate = group('Browned meat', parent=pan)
    plate['inside'] = pan['wall']
    racks, pieces, link = meats(plate)
    for i, rack in enumerate(racks):
        support = group('Bone-in portion', parent=plate)
        rack.parent = support
        rack.location.z = HALF
        _return(support, 'rack', (2*i-1)*5.43, RACK_Y, BASE, adding)
    for strip, col, row in strips(plate):
        strip.parent = racks[row//2].parent
        strip.location = 3.4*(col-1), (row%2-.5)*4.35, 2*HALF
        if adding:
            # Keep the rind just above the rib crests until both settle.
            key(strip, 40, (strip.location.x, strip.location.y, 2*HALF+.024))
            key(strip, 41, (strip.location.x, strip.location.y, 2*HALF))
        strip.rotation_euler.z = pi/2
    for i, piece in enumerate(pieces):
        _return(piece, 'shoulder', (i-1.5)*5.22, -4.53, BASE, adding)
    _return(link, 'link', 0, -9.65, BASE, adding)


def _scoop(parent):
    tool = grain_scoop(parent)
    poses = {}
    for f in range(1, 83):
        approach, retreat = ease(f, 35, 46), ease(f, 67, 82)
        tilt = .32*approach+.17*ease(f, 46, 66)-.49*retreat
        x = 3.95+1.57*min(5, max(0, (f-46)/4))
        lip = Vector((x+48*(1-approach)+35*retreat, RACK_Y, 14.5))
        key(tool, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def pulses(pan, *, adding=False):
    # Mirror the transfer rig rather than steering a loose bean in the air.
    for side in (-1, 1):
        root = group('Bean lane', parent=pan)
        if side < 0:
            root.rotation_euler.z = pi
            root.location.y = 2*RACK_Y
        poses = _scoop(root) if adding else None
        for i in range(6):
            column = beans(root, [(0, (j-2.5)*1.02, 0, .08*sin(i+j)) for j in range(6)])
            column['body'] = column.name
            column['inside'] = pan['wall']
            end = (1.45+1.57*i, RACK_Y, SEEDS)
            if adding:
                slide(column, poses, 46+4*i, .83+1.51*i, 0, .01, 0, end, 0, clearance=.76)
            else:
                column.location = end


def leaves(pan, height, *, adding=False):
    for i, side in enumerate((-1, 1)):
        herb = bay_leaf(pan)
        herb['inside'] = pan['wall']
        for f in FRAMES:
            t = ease(f, 70+4*i, 84+4*i) if adding else 1
            key(herb, f, (side*5, RACK_Y, height(f)+.09+70*(1-t)), (.48*(1-t), 0, side*(2-t)*.67))


def load(view):
    pan = dutch_oven()
    skillet_hob(pan, Heat.MEDIUM)
    soffritto(pan)
    roast_cuts(pan, adding=True)
    pulses(pan, adding=True)
    leaves(pan, lambda f: COVER-.12, adding=True)
    for i, start in enumerate((77, 88)):
        pour_tablespoon('White vinegar', '#f4d37e', (6-1.6*i, -3-5*i, 12.62),
                        lambda f, height=BASE+4.9-.3*i: height, start, start+7)
    cam = camera((0, 0, 6), 58)
    for f in FRAMES:
        wide = 1-ease(f, 32, 54)
        follow = ease(f, 1, 31)
        frame_camera(cam, f, (0, (1+9*follow)*wide, 6+5*wide), 54+(14+24*follow)*wide,
                     40 if view == 'main' else 53)
