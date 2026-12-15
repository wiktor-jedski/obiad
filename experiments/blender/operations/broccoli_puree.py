"""Move off the hotplate before blending; pulse only with the guard fully submerged."""

from math import cos, sin, tau

from assets.appliances.hob import Heat
from assets.cookware.pot import pot
from assets.cookware.trivet import trivet
from assets.utensils.immersion_blender import immersion_blender
from core.camera import camera
from core.materials import tint
from core.motion import ease, hidden_at, key
from core.primitives import group
from core.timing import FRAMES
from effects.boil import vortex
from operations.broccoli_pot import COOKED, HOT, PUREE, SMOOTH, broth, vegetables
from operations.seasoning import shake


def _soften(piece, end):
    # Collapse the tender crown from the top into the circulating stock.
    # Its base stays on the crosscut underneath until fully below the liquid.
    bud = piece.children[0]
    bud.shape_key_add(name='Tender broccoli')
    pureed = bud.shape_key_add(name='Pulled under')
    for v in pureed.data:
        v.co.z *= .52
    pureed.value = 0
    pureed.keyframe_insert(data_path='value', frame=end-12)
    pureed.value = 1
    pureed.keyframe_insert(data_path='value', frame=end)
    hidden_at(bud, end, False)
    hidden_at(bud, end+1, True)


def blend(view):
    landing = 47
    trivet(landing)
    pan = pot(0)
    color = tint(COOKED, [(44, COOKED), (68, '#7ea933'), (87, PUREE)])
    top, _ = broth(pan, color, lambda f: HOT+(SMOOTH-HOT)*ease(f, 45, 80), heat=Heat.TO_OFF)
    cuts, forks = vegetables(pan, cooked=True, reserved=True)
    current = group('Circulating vegetables', parent=pan)
    for i, cut in enumerate(cuts):
        cut.parent = current
        for mesh in cut.children_recursive:
            if mesh.type == 'MESH':
                hidden_at(mesh, 60+i%12, False)
                hidden_at(mesh, 61+i%12, True)
    for i, fork in forks.items():
        fork.parent = current
        _soften(fork, 58+4*i)
    tool = immersion_blender()
    cam = camera((5.1, 0, 6.7), 44, 60 if view == 'main' else 68)
    origin = cam.location.copy()

    def center(f):
        radius = 2.18*ease(f, 79, 84)
        a = tau*ease(f, 79, 95)
        return radius*cos(a), radius*sin(a)

    for f in FRAMES:
        move = ease(f, 12, 32)
        lift = ease(f, 7, 14)-ease(f, 30, 36)
        key(pan, f, (landing*move, 0, 3.2*lift))
        key(cam, f, (origin.x+(landing-5.1)*move, origin.y, origin.z))
        plunge = ease(f, 32, 45)-ease(f, 95, 105)
        x, y = center(f)
        key(tool, f, (landing+x, y, .69+10.87*(1-plunge)), (0, .34*(1-plunge), 0))
        key(current, f, (0, 0, .11*ease(f, 45, 54)), (0, 0, 3.9*ease(f, 45, 83)))
    vortex(top, 46, 95, center)


def season(view):
    trivet()
    pan = pot(0)
    broth(pan, PUREE, SMOOTH)
    occupied = []
    for pepper in (False, True):
        shake(pan, occupied, pepper=pepper, level=SMOOTH)
    camera((4.8, 0, 5.57), 49, 48 if view == 'main' else 64)
