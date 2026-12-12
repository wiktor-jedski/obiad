"""Frame a target with an orthographic camera. Width is in cm; angles are in degrees."""

from math import cos, radians, sin

import bpy
from mathutils import Vector

from core.primitives import link


def camera(target, width, elevation: float = 35, azimuth: float = 0):
    az, el = radians(azimuth), radians(elevation)
    d = Vector((cos(el)*sin(az), -cos(el)*cos(az), sin(el)))
    data = bpy.data.cameras.new('Orthographic')
    data.type = 'ORTHO'
    data.ortho_scale = width
    data.clip_end = 2000
    cam = link('Recipe camera', data, Vector(target)+d*width*3)
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = cam
    return cam
