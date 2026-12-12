"""Plate and top diagonal toasts in two batches of twelve."""

from math import cos, pi, sin

from assets.cookware.platter import FLOOR, platter
from assets.ingredients.baguette import COUNT, HALF_INCH, baguette_slice, finishes
from assets.ingredients.caprese import QUARTER_INCH, ROUNDS, round_slice
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.crostini import frame_camera

PLATES = (-15.2, 15.2)
TOP = FLOOR+HALF_INCH+2*QUARTER_INCH


def seat(i):
    row, col = divmod(i, 6)
    return PLATES[col//3]+8*(col%3-1), (row-1.5)*7.48


def cheese_centre(i):
    x, y = seat(i)
    return x+.57+.14*sin(i), y+.43+.14*cos(i)


def _place(piece, i):
    """Keep the cut face in view and finish the roll above the previous layer."""
    row, col = divmod(i, 6)
    land = 18+row*8+col%3*3+41*(col//3)
    x, y, z = piece.location
    angle = piece.rotation_euler.z
    for f in range(land-18, land+1):
        a = 1-ease(f, land-15, land-3)
        t = (land-f)/18
        key(piece, f, (x-.72*a, y+1.55*a, z+45*t*t), (-pi/2+.92*a, 0, angle+.41*a))


def arrange(*, cheese=True, moving=False):
    plates = [platter('Bruschetta platter', (x, 0, 0)) for x in PLATES]
    golden = ((1, .71),)
    materials = finishes(first=golden, second=golden)
    for i in range(COUNT):
        x, y = seat(i)
        plate = plates[i%6//3]
        cut = baguette_slice(i, materials, plate)
        cut['body'] = cut.name
        cut.location = (x-plate.location.x, y, FLOOR+HALF_INCH/2)
        cut.rotation_euler = (pi, 0, .13*sin(1.7*i))
        for white in range(1+cheese):
            part = round_slice(i%ROUNDS, cheese=white, batch=i//ROUNDS)
            part.parent = plate
            part['body'] = part.name
            cx, cy = cheese_centre(i) if white else (x+.04, y-.57)
            z = FLOOR+HALF_INCH+QUARTER_INCH*(white+.5)
            part.location = (cx-plate.location.x, cy, z)
            part.rotation_euler = (-pi/2, 0, .42*sin(i*1.3))
            if moving and white == cheese:
                _place(part, i)
    return plates


def layer(view, *, cheese):
    arrange(cheese=cheese, moving=True)
    cam = camera((0, 0, 5), 64)
    for f in FRAMES:
        across = ease(f, 38, 63)
        wide = ease(f, 78, 105)
        target = (PLATES[1]*(2*across-1)*(1-wide), 0, 3.8-2.8*wide)
        angle = 55 if view == 'high' else 41
        frame_camera(cam, f, target, 49+18*wide, angle+5*wide, 3)
