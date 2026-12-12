"""A low brining bath, clear basin and lidded storage box. Dimensions are half spans."""

from math import cos, pi, sin
from typing import NamedTuple

from assets.cookware.vessel import vessel
from core.materials import translucent
from core.palette import TEAL
from core.primitives import box, cyl, group, tube


class Size(NamedTuple):
    x: float
    y: float
    rim: float
    corner: float


FLOOR = .41
BATH = Size(16.2, 4.82, 3.64, 1.49)
BASIN = Size(16.4, 14.1, 5.86, 2.12)
STORE = Size(14.55, 13.66, 8.04, 1.77)


def _trim(parent, name, size, offset, z, radius, color):
    x, y, _, r = size
    path = []
    for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for k in range(13):
            a = (i+k/12)*pi/2
            path.append((sx*(x-r)+(r+offset)*cos(a), sy*(y-r)+(r+offset)*sin(a), z))
    return tube(name, path+path[:1], radius, color, parent)


def container(size, loc=(0, 0, 0)):
    x, y, rim, r = size
    name = {BATH: 'Dipping tray', BASIN: 'Brining basin', STORE: 'Storage box'}[size]
    body = group(name, loc)
    shell = translucent('Clear pressed walls', '#92cbd3', .115)
    vessel(name+' walls', [
        (x-.72, y-.72, r-.72, 0), (x-.33, y-.33, r-.33, 0), (x+.13, y+.13, r+.13, .22),
        (x+.28, y+.28, r+.28, .64), (x+.33, y+.33, r+.33, rim-.25),
        (x+.33, y+.33, r+.33, rim), (x, y, r, rim), (x, y, r, rim-.2),
        (x, y, r, .81), (x-.15, y-.15, r-.15, .55), (x-.4, y-.4, r-.4, FLOOR),
        (x-.59, y-.59, r-.59, FLOOR),
    ], shell, body)
    _trim(body, 'Rolled lip', size, .22, rim-.17, .17, '#78b6bf' if size != BATH else TEAL)
    _trim(body, 'Light at base', size, -.08, .19, .095, '#accecf')
    if size == BATH:
        _trim(body, 'Tray band', size, .31, rim-.51, .096, '#f5e3bf')
    if size == STORE:
        _trim(body, 'Retaining ridge', size, .35, rim-.75, .14, '#69969d')
    return body


def snap_lid(body):
    """The gasket sits on the rim; the hinged side clips catch below its bead."""
    x, y, rim, r = STORE
    lid = group('Airtight lid', (0, 0, rim), body)
    lid['body'] = lid.name
    cover = translucent('Clear lid', '#b6e0e9', .085)
    vessel('Lid panel', [(x+.56, y+.56, r+.56, .19), (x+.56, y+.56, r+.56, .61),
                         (x+.51, y+.51, r+.51, .69), (x-.77, y-.77, r-.77, .69),
                         (x-1, y-1, r-1, .53), (x-1.11, y-1.11, r-1.11, .53)], cover, lid)
    _trim(lid, 'Seal', STORE, .16, .15, .15, '#265766')
    _trim(lid, 'Aqua rim', STORE, .28, .5, .31, '#479c99')
    _trim(lid, 'Moulded inset', STORE, -.88, .61, .095, '#a2dcd7')
    clips = []
    for side in (-1, 1):
        cyl('Latch pivot', (side*(x+.81), 0, .41), .29, 9.2, TEAL, .075, lid, (pi/2, 0, 0))
        clip = group('Side catch', (side*(x+.81), 0, .41), lid)
        box('Latch', (0, 0, -1.26), (.57, 8.62, 2.67), '#52a59c', .27, clip)
        box('Catch', (-side*.14, 0, -2.13), (.61, 8.54, .38), '#47868b', .15, clip)
        for drop in (1.67, 1.97):
            box('Thumb grip', (side*.29, 0, -drop), (.13, 5.84, .14), '#a2dcd7', .06, clip)
        clips.append((side, clip))
    return lid, clips
