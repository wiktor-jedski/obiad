"""Raise the heat, then centre the empty skillet on the glowing ring."""

from assets.appliances.hob import ELEMENT_WIRE_RADIUS, ELEMENT_Z, PLATE_HEIGHT, Heat
from assets.cookware.skillet import skillet
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.preheat import skillet_hob


def warm_skillet(view):
    pan = skillet()
    skillet_hob(pan, Heat.TO_MEDIUM_LOW)
    base = -PLATE_HEIGHT-ELEMENT_Z-ELEMENT_WIRE_RADIUS
    cam = camera((-10.1, 6, 2.35), 94, 37 if view == 'main' else 57)
    start = cam.location.copy()
    for f in FRAMES:
        lift = ease(f, 48, 62)
        slide = ease(f, 57, 91)
        down = ease(f, 87, 103)
        key(pan, f, (-30.2*(1-slide), 0, base*(1-lift)+4.2*(lift-down)))
        key(cam, f, (start.x+14.43*slide, start.y, start.z))
        width = 94-10*ease(f, 1, 35)
        cam.data.ortho_scale = width-(16 if view == 'main' else 4)*slide
        cam.data.keyframe_insert('ortho_scale', frame=f)
