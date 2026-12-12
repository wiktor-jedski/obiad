"""Cover and load the roaster, optionally retrieving it for a fork test."""
from math import cos, pi, radians, sin

from mathutils import Vector

from assets.appliances.oven import RACK, oven
from assets.cookware.roaster import SEAT, lid, roaster
from assets.ingredients.braise import braise
from assets.utensils.fork import fork
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES, LAST

SEATED = {False: (69, 91, LAST), True: (34, 43, 51, 59)}
LIFT = 89


def _fork_test(bite):
    # The fork enters the detached region only and travels with its own piece.
    tool = fork(bite)
    for f in FRAMES:
        approach = ease(f,73,81)
        enter = ease(f,80,88)
        pull = ease(f,92,102)
        key(tool,f,(3.1+72*(1-approach)+3*(1-enter),-2.55,1.03+10*(1-enter)),(0,-.75,.18))
        key(bite,f,(7*pull,4*pull,8*ease(f,LIFT,98)),(0,0,-.22*pull))


def roast(view, *, final):
    # Both views use the same moving camera for the door sweep and close-up.
    _, door = oven()
    dish = roaster()
    dish['seated'] = SEATED[final]
    bite = braise(dish, roasted=final)
    cover_lid = lid(dish)
    if final:
        _fork_test(bite)
    cam = camera((0,-24,20),60,47,10)
    seated, closed, *_ = SEATED[final]
    for f in FRAMES:
        cover = ease(f,2,11 if final else 23)
        insert = ease(f,21 if final else 43,seated)
        close = ease(f,35 if final else 71,closed)
        reopen = ease(f,*SEATED[final][2:]) if final else 0
        retrieve = ease(f,60,71) if final else 0
        uncover = ease(f,71,80) if final else 0
        travel = insert-retrieve
        key(door,f,rot=(pi/2*(1-close+reopen),0,0))
        key(dish,f,(0,-24+43*travel,RACK+1.5*(1-travel)))
        key(cover_lid,f,(-4*(1-cover)-12*uncover,4.5*(1-cover),SEAT+11*(1-cover)+39*uncover))
        # Two locked shots connected by a short pull-back. Hold the wide
        # framing for the complete oven operation, including the door sweep.
        wide = ease(f,11,21) if final else ease(f,23,43)
        detail = ease(f,69,79) if final else 0
        wide -= detail
        target = Vector((5*detail,-24*(1-wide),28.5-6.5*wide-7*detail))
        width = 68+38*wide-16*detail
        el = radians(47-40*wide+5*detail)
        az = radians(10+2*wide)
        d = Vector((cos(el)*sin(az),-cos(el)*cos(az),sin(el)))
        key(cam,f,target+d*width*3,(-d).to_track_quat('-Z','Y').to_euler())
        cam.data.ortho_scale = width
        cam.data.keyframe_insert('ortho_scale',frame=f)
