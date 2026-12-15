"""Dress the greens, fold them with a pair of servers and bring the bowl forward."""

from math import atan, cos, pi, sin

from assets.containers.dressing_jar import BASE, PROFILE, RADIUS, RIM, dressing_jar
from assets.cookware.salad_bowl import FLOOR
from assets.utensils.spoons import wooden_spoon
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid
from operations.crostini import frame_camera
from operations.garnish import pile_top
from operations.leafy_salad import salad
from operations.pour import flow, tip
from operations.shake_dressing import LEVEL
from operations.vinaigrette import MIXED


def _dress(pile, pieces):
    start, end, flight = 9, 41, 5
    jar = dressing_jar()
    reach = group('Across the greens')
    jar.parent = reach
    gloss = finish('Balsamic vinaigrette', MIXED, .16)
    plane = horizontal_cut('Mixed dressing', [(0, BASE), *PROFILE, (0, RIM)], gloss, jar)
    lip = (0, 0, max(s.hi[2] for s in pile)+4.95)
    angles = tip(jar, plane, PROFILE, lip, atan((RIM-LEVEL)/RADIUS), start, end,
                 approach=1, retreat=(42, 52), offset=-9)

    def spout(f):
        t = ease(f, start, end)
        return -7.29+10.94*t, 1.86*cos(2*pi*t), lip[2]

    contacts = {}
    for f in FRAMES:
        x, y, _ = spout(f)
        key(reach, f, (x-34*ease(f, 42, 52), y, 0))
        if start <= f <= end:
            pt, normal = pile_top(pile, x+2.54, y)
            contacts[f+flight] = pt.z
            if abs(normal.z) > .27:
                # Keep the dressing on its actual support throughout the toss.
                index = next(i for i, s in enumerate(pile)
                             if (s.lo <= pt).all() and (s.hi >= pt).all()
                             and s.tree.find_nearest(pt)[3] < .005)
                support = pieces[index]
                local = support.matrix_basis.inverted()
                roll = (local.to_3x3() @ normal).to_track_quat('Z', 'Y').to_euler()
                r = .47+.12*cos(f*.61)
                glaze = liquid(ball('Dressing glaze', local @ pt, (r, .85*r, .106), gloss, support, roll))
                scale_at(glaze, f+flight-1, (0,)*3)
                scale_at(glaze, f+flight+4, (1,)*3)
    flow('Vinaigrette stream', gloss, spout, 2.54, lambda f: contacts[max(start+flight, f)],
         .51, angles, flight, ripples=False, highlight='#d68443')
    return lip[2]


def _toss(bowl, pieces):
    fold = group('Fold salad', parent=bowl)
    for i, piece in enumerate(pieces):
        piece.parent = fold
        x, y, z = piece.location
        pitch, tilt, roll = piece.rotation_euler
        if piece.name.startswith('Butter lettuce'):
            # The servers turn up the outer leaves while the base stays in the bowl.
            for f in range(54, 88):
                rise = ease(f, 54+i%5, 68)-ease(f, 69, 81+i%7)
                up = min(1., (z-FLOOR)/2)*rise
                curl = up*(x*x+y*y)/64
                key(piece, f, (x*(1-.05*curl), y*(1-.05*curl), z+up+.87*curl),
                    (pitch+.42*curl*sin(i), tilt+.4*curl*cos(i), roll+.54*curl))
        else:
            # Upper pieces lift slightly further, then settle back on their supports.
            key(piece, 55, (x, y, z))
            key(piece, 69, (x, y, z+1.12+.55*(i/len(pieces))**3))
            key(piece, 86, (x, y, z))
    for f in range(54, 88):
        key(fold, f, rot=(0, 0, 1.24*ease(f, 54, 87)))
    for side in (-1, 1):
        spoon = wooden_spoon()
        for f in range(42, 93):
            enter = 1-ease(f, 42, 50)
            lift = ease(f, 54, 68)-ease(f, 71, 84)
            leave = ease(f, 84, 92)
            a = 1.24*ease(f, 54, 87)
            r = side*(10.54+24*enter+46*leave)
            height = 5.27+2.34*lift+16*(1-ease(f, 42, 55))+19*ease(f, 79, 92)
            key(spoon, f, (r*cos(a), r*sin(a)-22*enter, height),
                (0, -.34, a+(pi if side < 0 else 0)))
    for f in range(87, 106):
        key(bowl, f, (0, -4.43*ease(f, 87, 104), .94*sin(pi*(f-87)/18)))


def toss_salad(view):
    bowl, pieces, pile = salad()
    height = _dress(pile, pieces)
    _toss(bowl, pieces)
    cam = camera((0, 0, 10), 50)
    for f in FRAMES:
        serve = ease(f, 83, 105)
        active = ease(f, 44, 60)-ease(f, 76, 91)
        frame_camera(cam, f, (0, -4.43*serve, height*.59-serve*3.3+.68*active), 48-10*serve,
                     (36 if view == 'main' else 51)+10*serve)
