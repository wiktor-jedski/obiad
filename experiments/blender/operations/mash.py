"""Press the warm potatoes in a serpentine path, then let the steam subside."""

from math import cos, hypot, sin, tau

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.potato import BOILER, potato
from assets.utensils.masher import PITCH, masher
from core.camera import camera
from core.motion import ease, key, scale_at
from effects.steam import steam

CENTERS = ((-5.22, 3.32), (0, 3.32), (5.22, 3.32), (5.22, -3.32), (0, -3.32), (-5.22, -3.32))
PRESS = 1.83


def pressed_potato(x, y, hit=None):
    """Return the deformed flesh, or key the press at a specified strike."""
    root = potato((x, y, FLOOR))
    flesh, = root.children
    flesh['role'] = 'soft'
    flesh.shape_key_add(name='Boiled')
    crushed = flesh.shape_key_add(name='Riced')
    for point in crushed.data:
        a, b, z = point.co
        t = z/(2*BOILER.radius)
        rough = .18*sin(5*a+2*b+x)+.14*cos(4*b-3*a+y)+.16*sin(7*a-3*b)
        a = a*(1.55+.33*rough)+.19*sin(3*b-y)-.05*x
        b = b*(1.34+.3*rough)+.22*cos(2*a+x)-.21*y
        # Keep the outer potatoes on the flat part of the bowl floor.
        edge = max(1, hypot(x+a, y+b)/10)
        a, b = (x+a)/edge-x, (y+b)/edge-y
        ridge = .5-.5*cos(tau*b/PITCH)
        point.co = a, b, PRESS*t**.75 + (.52*ridge+.26*sin(a+b+x)+rough)*t
    if hit is None:
        crushed.value = 1
    else:
        for f in range(hit-4, hit+1):
            crushed.value = ease(f, hit-4, hit)
            crushed.keyframe_insert(data_path='value', frame=f)
    return flesh


def mash(view):
    shell = bowl()
    press = masher()
    for i, (x, y) in enumerate(CENTERS):
        hit = 10+12*i
        pressed_potato(x, y, hit)
        key(press, hit-6, (x, y, FLOOR+5.88))
        for f in range(hit-4, hit+1):
            depth = (2*BOILER.radius-PRESS)*ease(f, hit-4, hit)
            key(press, f, (x, y, FLOOR+2*BOILER.radius-depth))
        key(press, hit+3, (x, y, FLOOR+5.88))
    # Lift past the rolled rim before withdrawing, leaving the mash still.
    key(press, 77, (-6, -3.32, 8.18))
    key(press, 91, (-24.5, -3.32, 8.18))
    for i, (x, y) in enumerate(CENTERS[:3]):
        vapor = steam(shell, x, y, 0, 8.7-i*.47, x)
        key(vapor, 6+12*i, (x, y, FLOOR+4.5))
        key(vapor, 10+12*i, (x, y, FLOOR+2.09))
        scale_at(vapor, 66+5*i, (1,)*3)
        scale_at(vapor, 88+5*i, (0,)*3)
    cam = camera((0, 0, 7.3), 45, 50 if view == 'main' else 64, 5)
    key(cam, 83, cam.location)
    cam.data.keyframe_insert(data_path='ortho_scale', frame=83)
    cam.location.z -= 1.6
    key(cam, 102, cam.location)
    cam.data.ortho_scale = 36 if view == 'main' else 42
    cam.data.keyframe_insert(data_path='ortho_scale', frame=102)
