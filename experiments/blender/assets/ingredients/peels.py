"""Root profiles and paper-thin skin patches. The peeled flesh stays rigid."""

from dataclasses import dataclass
from math import cos, pi, sin, sqrt, tau

from core.materials import mat
from core.primitives import group, mesh, sections, tube


@dataclass(frozen=True)
class Root:
    name: str
    radius: float
    length: float
    flesh: str
    shades: tuple[str, str, str]
    taper: float = 0.

    def cross_section(self, t):
        if self.taper:
            r = self.radius-self.taper*t
            return r, r, (.5-t)*self.length
        u = 1-2*t
        return self.radius*sqrt(1-u*u), self.radius, u*self.length/2

    def surface(self, t, angle, thickness=0.):
        r, z, y = self.cross_section(t)
        return ((r+thickness)*sin(angle), y, z+(r+thickness)*cos(angle))

    def peeled(self, x, y):
        body = group(self.name.capitalize(), (x, y, 0))
        rings = [[self.surface(.002+.996*i/32, j*tau/48) for j in range(48)] for i in range(33)]
        sections('Peeled '+self.name, rings, self.flesh, body, .025)
        return body


CARROT = Root('carrot', 1.96, 10., '#f67a22', ('#bc581d', '#a74917', '#d46928'), .94)
POTATO = Root('potato', 3.6, 9., '#ffe4a0', ('#b17a44', '#805336', '#b8804b'))
CELERIAC = Root('celeriac', 4.5, 9., '#f9f0cf', ('#a88a6d', '#795b40', '#b2997c'))
ONION_R = 3.42
COPPER = ('#d17428', '#ae531b', '#e69735')


def onion(x, y):
    body = group('Sweet onion', (x, y, 0))
    rings = []
    for i in range(33):
        a = pi*(.01+.98*i/32)
        r = ONION_R*sin(a)
        z = ONION_R*(1-cos(a))
        rings.append([(r*cos(j*tau/48), r*sin(j*tau/48), z) for j in range(48)])
    sections('Peeled onion', rings, '#fbefca', body)
    for j in range(12):
        theta = j*tau/12
        points = []
        for k in range(21):
            a = .17+2.80*k/20
            r = ONION_R*sin(a)
            points.append((r*cos(theta), r*sin(theta), ONION_R*(1+cos(a))))
        tube('Onion vein', points, .025, '#e6ce93', body)
    return body


def skin(name, body, shades, surface, rows=24, columns=8):
    """One curved, striped sheet with a darker edge for the turned-over peel."""
    uv = [(i/rows, j/columns-.5) for i in range(rows+1) for j in range(columns+1)]
    pitch = columns+1
    faces = [(a, a+1, a+pitch+1, a+pitch) for i in range(rows) for j in range(columns)
             for a in (i*pitch+j,)]
    sheet = mesh(name, [surface(t, s) for t, s in uv], faces, shades[0], parent=body, smooth=True)
    sheet['role'] = 'soft'
    for color in shades[1:]:
        sheet.data.materials.append(mat(color))
    for face in sheet.data.polygons:
        column = face.index % columns
        if shades == COPPER:
            face.material_index = 1 if column == 0 else 2 if column in (3, 6) else 0
        else:
            spot = (face.index*73+face.index//columns*233) % 97
            face.material_index = 1 if spot < 4 else 2 if spot < 25 else 0
    rim = sheet.modifiers.new('Skin thickness', 'SOLIDIFY')
    rim.thickness = .046
    rim.offset = 0
    return sheet, uv
