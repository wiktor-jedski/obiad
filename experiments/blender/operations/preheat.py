"""Bring a shallow oil film up to heat, or energise both oven elements."""

from math import cos, radians, sin

from mathutils import Vector

from assets.appliances.hob import ELEMENT_WIRE_RADIUS, ELEMENT_Z, Heat, hob
from assets.appliances.oven import oven
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from core.camera import camera
from core.materials import linear, tint
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from effects.frying import pan_steam
from operations.oil import drizzle


def skillet_hob(pan, heat):
    """Seat the broad frying pan on the wire and put the dial beyond the rim."""
    plate = hob(pan, heat)
    plate.location.z -= ELEMENT_Z+ELEMENT_WIRE_RADIUS
    for child in plate.children:
        if child.type == 'EMPTY':
            child.location.x += 5
            child.location.y -= 7
    return plate


def heat_skillet(view, *, heat=Heat.TO_MEDIUM, dose=1.):
    """Scale jet and film area relative to two tablespoons; deepen a full film."""
    area = min(1., dose)
    depth = max(1., dose)
    pan = skillet()
    skillet_hob(pan, heat)
    pool, sheens = hot_oil(pan)
    arrival = 21

    def level(f):
        return FLOOR+.07*depth*ease(f, arrival, 68)

    drizzle((3, 0, 16.5), level, width=.67*dose**.5, ripples=True)
    for glint in sheens:
        glint.location.z = .07*(depth-1)
    for f in FRAMES:
        spread = (area*ease(f, arrival, 78))**.5
        hot = ease(f, 43, 82)
        scale_at(pool, f, (spread, spread, depth))
        key(pool, f, (0, 0, level(f)-.035*depth))
        for i, glint in enumerate(sheens):
            size = spread*(1+.038*hot*sin(i+f*.23))
            scale_at(glint, f, (size, size, spread))
            key(glint, f, rot=(0, 0, .13*hot*sin(f*.19+i)))
    pan_steam(pan, warming=True)
    camera((3, 5, 2.5), 68, 39, 12)


def preheat_oven(view):
    oven_body, _ = oven()
    pilot = tint('#ff9348', [(28, '#555c65'), (35, '#ff9348')])
    heat = tint('#f46b32', [(32, '#465060'), (56, '#e34b18'), (78, '#ff892b')])
    shader = heat.node_tree.nodes['Principled BSDF']
    shader.inputs['Emission Color'].default_value = linear('#ff5617')
    strength = shader.inputs['Emission Strength']
    for f, value in ((32, 0), (65, 3.6), (97, 4.1)):
        strength.default_value = value
        strength.keyframe_insert('default_value', frame=f)
    for part in oven_body.children:
        if part.name.startswith('Pilot light'):
            part.active_material = pilot
        elif part.name.startswith('Heating element'):
            part.active_material = heat
        elif part.name.startswith('Dial mark'):
            left = part.location.x < 0
            pivot = -19 if left else 19
            for f in range(1, 38):
                delta = -2.2*(1-ease(f, 3 if left else 15, 20 if left else 35))
                x = pivot+.63*cos(delta)+1.46*sin(delta)
                z = 37+1.46*cos(delta)-.63*sin(delta)
                key(part, f, (x, -4.76, z), (0, .38+delta, 0))
        elif part.type == 'LIGHT':
            for f, power in ((24, 0), (46, 5600)):
                part.data.energy = power
                part.data.keyframe_insert('energy', frame=f)

    # Look up and down through the closed glass: the two door rails hide
    # the heaters from a single straight-on view.
    cam = camera((0, 0, 35), 62)
    for f in FRAMES:
        wide = ease(f, 26, 47)
        angle = radians(-21*wide+37*ease(f, 60, 86))
        d = Vector((0, -cos(angle), sin(angle)))
        target = Vector((0, 0, 34-14*wide))
        key(cam, f, target+d*220, (-d).to_track_quat('-Z', 'Y').to_euler())
        cam.data.ortho_scale = 62+14*wide
        cam.data.keyframe_insert('ortho_scale', frame=f)
