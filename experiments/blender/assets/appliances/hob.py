"""Cast-iron hotplate, heating element and optional temperature control."""

from enum import Enum, auto
from math import cos, sin, tau

from core.materials import linear, mat, tint
from core.motion import ease, key
from core.palette import STEEL
from core.primitives import arc, box, cyl, group, tube
from core.timing import FRAMES

PLATE_RADIUS = 10.37
PLATE_HEIGHT = 1.34
ELEMENT_RADIUS = 9.78
ELEMENT_Z = -.26
ELEMENT_WIRE_RADIUS = .42
CONTROL_POSITION = (16.9, -5.3, -.55)
CONTROL_SIZE = (10.16, 8.44, 1.04)
DIAL_INCREMENT = .94


class Heat(Enum):
    TO_MEDIUM = auto()
    MEDIUM = auto()
    TO_LOW = auto()
    TO_MEDIUM_LOW = auto()
    MEDIUM_LOW = auto()
    LOW = auto()
    TO_MEDIUM_HIGH = auto()
    MEDIUM_HIGH = auto()
    TO_HIGH = auto()
    HIGH = auto()
    TO_OFF = auto()


# The five marks run from cold to hot. Fractional positions lie between marks.
_WARM_UP = {Heat.TO_MEDIUM_LOW: .5, Heat.TO_MEDIUM: 0, Heat.TO_MEDIUM_HIGH: -1, Heat.TO_HIGH: -2}
_COOL_DOWN = {Heat.TO_LOW: (0, 1), Heat.TO_OFF: (1, 2)}


def _heating_element(heat):
    medium_low = heat in (Heat.TO_MEDIUM_LOW, Heat.MEDIUM_LOW)
    target = .57 if medium_low else .17 if heat is Heat.LOW else 1.
    color = '#dd6028' if medium_low else '#be4820' if heat is Heat.LOW else '#ff7528'
    if heat in (Heat.TO_MEDIUM_HIGH, Heat.MEDIUM_HIGH):
        target, color = 1.4, '#ff8b29'
    elif heat in (Heat.TO_HIGH, Heat.HIGH):
        target, color = 1.8, '#ffa231'
    if heat is Heat.TO_LOW:
        ring = tint('#be4820', [(12, '#ff7528'), (45, '#be4820')])
    elif heat is Heat.TO_OFF:
        ring = tint('#536167', [(12, '#be4820'), (45, '#536167')])
    elif heat in _WARM_UP:
        ring = tint(color, [(31, '#536167'), (63, color)])
    else:
        ring = mat(color).copy()
    shader = ring.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Emission Color'].default_value = linear('#ff6e19')
    power = shader.inputs['Emission Strength']
    for f in FRAMES[::4]:
        if heat is Heat.TO_LOW:
            strength = 1-.83*ease(f, 12, 45)
        elif heat is Heat.TO_OFF:
            strength = .17*(1-ease(f, 12, 45))
        elif heat in _WARM_UP:
            strength = target*ease(f, 32, 63)
        else:
            strength = target
        power.default_value = (.86+.2*cos(f*.24)) * strength
        power.keyframe_insert(data_path='default_value', frame=f)
    return ring


def _temperature_control(plate):
    panel = group('Temperature control', CONTROL_POSITION, plate)
    box('Control base', (0, 0, -.35), CONTROL_SIZE, '#43565d', .51, panel)
    cyl('Dial surround', (0, 0, .22), 3.91, .44, '#f3e5c4', .16, panel)
    for i, color in enumerate(('#62818a', '#b48f61', '#e37a29', '#e35626', '#bc341f')):
        a = (2-i)*DIAL_INCREMENT
        box('Temperature mark', (-3.15*sin(a), 3.15*cos(a), .49), (.41, .96, .13), color, .061,
            panel, (0, 0, a))
    dial = group('Heat knob', parent=panel)
    cyl('Dial', (0, 0, .96), 2.28, 1.04, '#304047', .22, dial)
    box('Heat indicator', (0, 1.27, 1.55), (.45, 1.54, .23), '#ffdf97', .1, dial)
    return dial


def hob(pan, heat: Heat):
    """Place the plate under the pan, showing the dial only for a heat change."""
    plate = group('Hotplate', pan.location)
    plate.location.z += pan.get('base', 0.)
    cyl('Cast iron', (0, 0, -PLATE_HEIGHT/2), PLATE_RADIUS, PLATE_HEIGHT, '#43565d', .32, plate, n=96)
    ring = _heating_element(heat)
    tube('Heating element', arc(ELEMENT_RADIUS, 0, tau, ELEMENT_Z, 96), ELEMENT_WIRE_RADIUS, ring, plate)
    tube('Hotplate trim', arc(10.3, 0, tau, -.77, 96), .105, STEEL, plate)
    if heat in _WARM_UP or heat in _COOL_DOWN:
        dial = _temperature_control(plate)
        if heat in _COOL_DOWN:
            start, end = 12, 45
            source, target = _COOL_DOWN[heat]
        else:
            start, end = 30, 62
            source, target = 2, _WARM_UP[heat]
        key(dial, start, rot=(0, 0, source*DIAL_INCREMENT))
        key(dial, end, rot=(0, 0, target*DIAL_INCREMENT))
    return plate
