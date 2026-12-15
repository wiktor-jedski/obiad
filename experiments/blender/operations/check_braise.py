"""Turn the shanks, baste from the centre well, test the meat and re-cover."""

from math import cos, pi, radians, sin

from assets.containers.measuring_jug import DEPTH, INTERIOR, measuring_jug
from assets.cookware.dutch_oven import SEAT, dutch_oven, lid
from assets.cookware.trivet import trivet
from assets.ingredients.shank import LANES
from assets.utensils.fork import fork
from assets.utensils.spoons import INSIDE, tasting_spoon
from core.camera import camera
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.timing import FRAMES
from effects.liquids import horizontal_cut, set_level
from effects.steam import steam
from operations.braiser import JUS, TOP, bay, liquid_layer, wisps
from operations.crostini import frame_camera
from operations.pour import flow, tip, tip_angles
from operations.sauce_shanks import glaze
from operations.shank_carry import carry_shanks
from operations.soffritto import BED, vegetables


def _baste(dish, level):
    tool = tasting_spoon()
    r = INSIDE[0][0]
    well = [(max(.01, rad), z) for rad, z in reversed(INSIDE)]
    plane = horizontal_cut('Basting spoonful', [(0, well[0][1]), *well, (0, 0)], JUS, tool)
    x, y = LANES[2]
    lip = (x+1.93, y, TOP+5.25)
    angles = tip_angles(well, 66, 75, .1)
    for f in FRAMES:
        down = ease(f, 55, 60)
        lift = ease(f, 61, 65)
        travel = ease(f, 62, 66)
        leave = ease(f, 76, 84)
        tilt = angles.get(f, .1*travel if f < 66 else pi/2*(1-leave))
        px = (lip[0]+r*cos(tilt))*travel
        z = level-.16+39*(1-down)+(lip[2]-level+.16)*lift+r*sin(tilt)
        key(tool, f, (px, 30*(1-down)+y*travel-71*leave, z+13*leave), (0, -tilt, 0))
        waterline = level if f < 62 else min(z-.12, lip[2])
        set_level(plane, f, waterline if f < 75 else -3)
    flow('Basting stream', JUS, lip, -1.93, lambda _: TOP, .52, angles, 4, ripples=False)
    glaze(dish, x, y, TOP, JUS, 70)


def _tenderness(cut):
    # The tines enter flesh beside the marrow. Pulling outward opens a small seam
    # in the cooked fascia while the bone and the tied outer rim stay fixed.
    piece = next(p for p in cut.children if p.type == 'MESH')
    piece.shape_key_add(name='Braised')
    gap = piece.shape_key_add(name='Release from bone')
    for p in gap.data:
        x, y, z = p.co
        d = ((x-1.28)**2+(y+.86)**2)**.5
        pull = ease(-z, 1.53, 1.89)*ease(d, 1.68, 2.01)*(1-ease(d, 3.8, 5.23))
        pull *= ease(-x, .41, 1.35)*(1-ease(abs(y+.86), .9, 2.65))
        p.co.x -= pull*.91
        p.co.z -= pull*.97
    for f in range(81, 93):
        gap.value = ease(f, 81, 86)-.81*ease(f, 87, 92)
        gap.keyframe_insert('value', frame=f)
    tool = fork()
    for part in tool.children:
        if part.name.startswith('Tine'):
            part['insert_into'] = cut.name
            part['insertion'] = [77, 89]
    x, y = LANES[3]
    for f in FRAMES:
        up = 1-ease(f, 72, 81)+ease(f, 86, 93)
        pull = ease(f, 81, 86)
        key(tool, f, (x+1.09+pull+57*up**2, y-.86, TOP-1.17+31*up+.98*pull),
            (0, -1.08+.28*pull, 0))


def check_braise(view):
    dish = dutch_oven()
    trivet()
    vegetables(dish)

    def level(f):
        return 1.3+.64*ease(f, 12, 27)

    sauce = liquid_layer(dish, level, JUS)
    bay(sauce, braised=True)
    wisps(sauce, end=98)
    jug = measuring_jug()
    lip = (3.1, -11.2, 16.4)
    plane = horizontal_cut('Hot water', [(0, -DEPTH), *INTERIOR, (0, 0)], WATER, jug)
    angles = tip(jug, plane, INTERIOR, lip, radians(64.86), 7, 22,
                 approach=1, retreat=(27, 39), offset=44)
    flow('Water jet', WATER, lip, -3.1, level, .7, angles, 5)
    vapor = steam(None, lip[0], lip[1], lip[2], 5.1, 3)
    for f, size in ((3, 0), (8, 1), (18, 1), (23, 0)):
        scale_at(vapor, f, (size,)*3)
    cuts = carry_shanks((0, BED), (0, BED), check=True)
    _baste(dish, level(55))
    _tenderness(cuts[-1])
    cover = lid(dish)
    key(cover, 86, (-65, 0, SEAT+8.1))
    key(cover, 97, (0, 0, SEAT+7.6))
    key(cover, 105, (0, 0, SEAT))
    cam = camera((0, 0, 8), 66)
    for f in FRAMES:
        close = ease(f, 52, 74)-ease(f, 86, 99)
        wide = 1-ease(f, 28, 54)
        frame_camera(cam, f, (wide*5, -1.6*close, 7+5*wide), 65+16*wide-13*close,
                     47 if view == 'main' else 62)
