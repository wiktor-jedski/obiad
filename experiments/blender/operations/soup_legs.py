"""Draw away the yellow fat, cool the drained legs and pull the meat from the shin."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.cookware.dipping_dish import FLOOR, dipping_dish
from assets.ingredients.drumstick import HEIGHT, drumstick, excess_fat, leg_bone
from assets.ingredients.poached_chicken import shred
from assets.ingredients.stew_beef import THICKNESS, chuck_finish, steak
from assets.utensils.fork import fork
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.steam import steam
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.peel import _release


def trim(view):
    board()
    blade = knife()
    key(blade, 1, (-6, -8, 6))
    for row in range(3):
        y = -5.93+7.61*row
        hit = 19+32*row
        stroke(blade, hit, (.35, y-2.27), 0, 3.2, 6.43, 26)
        for column in range(1 if row == 2 else 2):
            x = -6.73+column*13.58
            leg, *_ = drumstick()
            leg.location = (x, y, 0)
            leg.rotation_euler.z = pi if column == 0 else 0
            fat = excess_fat()
            if not column:
                # Reflect the local seam along the shin; both trim lines face the cook.
                for vertex in fat.children[0].data.vertices:
                    vertex.co.x *= -1
                fat.children[0].data.flip_normals()
            for f in range(hit, hit+17):
                t = ease(f, hit, hit+15)
                key(fat, f, (x+(2*column-1)*3.46*t, y-1.11*t, 0), (0, 0, -.02*pi*t))
    key(blade, 105, (-1, 8, 6.14))
    camera((0, 0, 2.98), 49, 49 if view == 'main' else 64, 4)


def _strip_skin(sheet, uv):
    points = {point: tuple(v.co) for point, v in zip(uv, sheet.data.vertices, strict=True)}
    for fold in sheet.children:
        hidden_at(fold, 20, False)
        hidden_at(fold, 21, True)

    def peel(t, s, phase):
        x, y, z = points[t, s]
        tear = ease(phase, t*.42, .37+t*.42)
        carry = ease(phase, .53, 1)
        xx = (t-.5)*8.71
        yy = -3.1+3.45*s
        zz = FLOOR+.12+1.1*(1+sin(t*12))*.51+.33*s*s
        return (x+(xx-x)*tear+22*carry, y+(yy-y)*tear,
                z+(zz-z)*tear+5.33*sin(pi*tear)+4.65*(tear-carry))
    _release(sheet, uv, 20, 37, peel)


def debone(view):
    board()
    discard = dipping_dish(28)
    discard.location.y = -4
    for i in range(4):
        bone = leg_bone(discard)
        bone.location = (0, .34+2.01*(i%2), FLOOR+.75+1.5*(i//2))
    # Finished portions occupy the rear lane. Work on the last leg as the steam clears.
    for i in (-1, 1):
        steak((-5, 6+i*2.39, THICKNESS/2), chuck_finish(cooked=True), rows=1)
    finished = group('Pulled dark meat', (9, 6.6, 0))
    finished['role'] = 'soft'
    for i in range(39):
        strip = shred(finished, (2.37*(i%4-1.5), 1.18*((i//4)%5-2), .73*(i//20)), i, width=1.38)
        strip.rotation_euler.z = .47*sin(i)
    leg, flesh, bone, sheet, uv = drumstick(cooked=True)
    leg.location = (6, -4, 0)
    for x in (-5.3, 3.8, 8.67):
        vapor = steam(None, x, 3.5 if x < 0 else -3, 3.42, 7.2, x)
        scale_at(vapor, 1, (1,)*3)
        scale_at(vapor, 23, (0,)*3)
    _strip_skin(sheet, uv)
    tool = fork()
    for obj in tool.children:
        if obj.name.startswith('Tine'):
            obj['insert_into'] = leg.name
            obj['insertion'] = [59, 87]
    for f in FRAMES:
        reach = ease(f, 47, 66)
        pull = ease(f, 67, 93)
        lift = ease(f, 93, 104)
        key(tool, f, (2.72-13.51*pull-24*(1-reach), -4, 2.98+11*(1-reach)-2.15*pull+6*lift),
            (0, -1.02, pi))
        key(bone, f, (3.4*pull, 0, HEIGHT/2-(HEIGHT/2-.75)*ease(f, 69, 82)))
    hidden_at(flesh, 68, False)
    hidden_at(flesh, 69, True)
    pile = group('Forked meat')
    pile['role'] = 'soft'
    for i in range(41):
        strip = shred(pile, (0, 0, 0), i, width=1.38, length=3.55+.6*sin(i))
        for item in (strip, *strip.children):
            hidden_at(item, 68, True)
            hidden_at(item, 69, False)
        row, col = divmod(i%20, 5)
        for f in range(69, 99):
            t = ease(f, 67+i%3, 93+i%6)
            x = 1.74+1.56*row-t*(15.63-1.16*row)
            y = -4+(col-2)*(.61+1.12*t)+.18*cos(i)
            z = .84*(i//20)+(1-t)*(.87+.42*sin(i))
            key(strip, f, (x, y, z), (0, 0, .51*t*cos(i*4)))
    cam = camera((0, 0, 3), 59)
    for f in FRAMES:
        follow = ease(f, 23, 45)-ease(f, 54, 89)
        frame_camera(cam, f, (1+13.5*follow, -1, 3.19), 54, 44 if view == 'main' else 59)
