"""Brined napa cabbage and its filling, measured along each leaf in centimetres."""

from math import pi
from typing import NamedTuple

import numpy as np

from core.materials import linear, mat
from core.primitives import box, group, mesh, sections


class Leaf(NamedTuple):
    name: str
    radius: float
    length: float
    width: float  # Half-width
    sweep: float
    color: str


# Inside out. The two outer blades fan in opposite directions from the cut heel.
LEAVES = (
    Leaf('Heart',       .64, 19.5, 2.45,   .1, '#d7d871'),
    Leaf('Inner leaf', 1.31, 21.3, 3.30, -.15, '#c6d659'),
    Leaf('Middle leaf',1.98, 24.7, 3.90,   .3, '#a7c746'),
    Leaf('Back wrap',  2.65, 27.1, 4.09,  2.5, '#8eaf33'),
    Leaf('Front wrap', 3.32, 29.8, 4.17, -2.3, '#55963a'),
)
AXIS_Z = 3.535


def _sheet(parent, layer, name, color, s, y, mid, half):
    """Closed sheet with independently rippled edges and a fleshy centre."""
    rows, cols = s.shape
    top = np.arange(s.size).reshape(rows, cols)
    faces = np.stack((top[:-1, :-1], top[1:, :-1], top[1:, 1:], top[:-1, 1:]), -1).reshape(-1, 4)
    rim = np.concatenate((top[:-1, 0], top[-1, :-1], top[:0:-1, -1], top[0, :0:-1]))
    nxt = np.roll(rim, -1)
    sides = np.column_stack((nxt, rim, rim+s.size, nxt+s.size))
    quads = np.vstack((faces, faces[:, ::-1]+s.size, sides))
    s = np.tile(s.ravel(), 2)
    y = np.tile(y.ravel(), 2)
    h = np.concatenate(((mid+half).ravel(), (mid-half).ravel()))
    coords = np.column_stack((s, y, AXIS_Z - LEAVES[layer].radius + h))
    obj = mesh(name, coords, quads, color, parent=parent, smooth=True)
    obj['role'] = 'soft'
    return obj, (s, y, h)


def _surface(i, t, u):
    spec = LEAVES[i]
    s = t * spec.length
    edge = np.abs(u)
    phase = 2.57*s - 3.9*edge + i*2.1 + u + .9*np.sin(1.38*s + u)
    ruffle = np.sin(phase) + .47*np.sin(phase*1.72 + i) + .23*np.sin(phase*3.1)
    w = (1.32 + (spec.width-1.32)*np.sin(2.26*t)) * np.sqrt(np.maximum(.001, 1-t**9))
    wave = .32*np.sin(s*.81+i) + .13*np.sin(s*1.58-i)
    y = spec.sweep*t + wave*np.sin(t*2) + u*w*(1 + .091*edge**2*ruffle*np.sin(2*t))
    rib = np.exp(-(u / (.68 - .58*t))**2)
    mid = edge**2*(.13 + .113*ruffle) + .05*np.cos(phase)*(1-rib)
    if i >= 3:
        # The free edge cups the sides of the bundle.
        mid += .41 * np.maximum(0, np.abs(y)-4.25)**1.4
    half = .069 + rib*(.141-.13*t)
    return s, y, mid, half


def _mix(a, b, weight):
    f = np.clip(weight, 0, 1)[..., None]
    return a * (1-f) + b*f


def _tint(obj, rgb):
    colors = obj.data.color_attributes.new(name='Tissue', type='FLOAT_COLOR', domain='POINT')
    colors.data.foreach_set('color', np.tile(rgb.astype('f').ravel(), 2))


def _blade(parent, i, material, *, seasoned, grid=None):
    spec = LEAVES[i]
    t, u = np.mgrid[0:1:161j, -1:1:49j] if grid is None else grid
    s, y, mid, half = _surface(i, t, u)
    edge = np.abs(u)
    # Forks curve outwards from a broad, tapering white midrib.
    phase = 1.37*s - 1.63*edge - 1.42*edge**2 + i + u*.38 + .4*np.cos(s)
    vein = np.sin(phase)
    fork = np.sin(phase + 2.3*(edge-.34))
    wrinkles = np.sin(8*y + s)*np.sin(4*s - y)
    branches = np.exp(-18*vein**2) + .53*np.exp(-30*fork**2)*np.clip(4*edge-1.6, 0, 1)
    branches *= np.sin(pi*edge)
    ridge = np.clip((.85*(1-t)**2 + .072 - edge)*17, 0, 1)
    half += .047*branches
    mid += (.048*wrinkles + .042*np.sin(2*phase))*edge
    leaf, points = _sheet(parent, i, spec.name, material, s, y, mid, half)
    blade_color = _mix(np.array(linear('#e5e391')), np.array(linear(spec.color)),
                      t*1.65 + .25*edge + .12*wrinkles)
    blade_color = _mix(blade_color, np.array(linear('#e4e67e')), .65*branches + .1*wrinkles)
    colors = _mix(blade_color, np.array(linear('#fff2c9')), ridge*(1-.62*t))
    if seasoned:
        # Small transfers of seasoning on the outside as well as the cut edges.
        stain = np.sin(s*2.3 + y) + np.cos(edge*19 - s*.7) + .72*np.sin(9*s+12*u)
        colors = _mix(colors, np.array(linear('#cc4417')), 1.53*(stain - 1.71) * (edge > .42))
    _tint(leaf, colors)
    return leaf, points


def _stuffing(parent, i, material):
    # Coating, in the same intrinsic coordinates as the leaf underneath.
    t, u = np.mgrid[.065:.95:115j, -1:1:25j]
    wobble = np.sin(81*t + i + u) + .58*np.sin(144*t - 2*u)
    width = (.65 if i else .48) + .085*wobble + .087*np.cos(29*t+i)
    u = u*width - .11 + .106*np.sin(22*t+i)
    s, y, mid, half = _surface(i, t, u)
    base = mid + half - .058
    flecks = np.random.default_rng(814+i).uniform(-1, 1, t.shape)
    chunks = .53*flecks + .26*np.cos(5*y-2*s) + .21*np.sin(7*s+3*y)
    peak = .41 + .1*chunks + .058*t
    peak = np.maximum(base+.073, np.minimum(.46 + .08*t, peak))
    paste, points = _sheet(parent, i, f'Chile filling {i+1}', material, s, y, (peak+base)/2, (peak-base)/2)
    red = _mix(np.array(linear('#8f160d')), np.array(linear('#f84a12')), .47+.69*chunks)
    _tint(paste, _mix(red, np.array(linear('#ffad38')), 3*(flecks-.76)))
    return paste, points


class _Strip(NamedTuple):
    color: str
    length: float = 2.45
    half_width: float = .112


_CARROT = _Strip('#ff962e')
_RADISH = _Strip('#ffd18c')
_SCALLION = _Strip('#458637', 3, .185)


def _matchstick(parent, i, j, s, y, angle, strip):
    # Cut vegetables ride the paste through the bend, including their ends.
    along, across = np.mgrid[-.5:.5:19j, -1:1:5j]
    along *= strip.length
    offset = across*strip.half_width + .076*np.cos(along*2)
    dx = along*np.cos(angle) - offset*np.sin(angle)
    dy = along*np.sin(angle) + offset*np.cos(angle)
    return _sheet(parent, i, f'Seasoned strips {i+1}.{j}', strip.color, s+dx, y+dy,
                  .405 + .038*np.sin(along*2), .085-.028*across**2)


def leaf(parent, i, material, *, stuffed=True):
    """Build a blade and its optional filling as sheets sharing a neutral fibre."""
    sheets = [_blade(parent, i, material, seasoned=stuffed)]
    if not stuffed:
        return sheets
    return sheets + filling(parent, i, material)


def filling(parent, i, material):
    """Seasoned vegetables on a layer, independent of the leaf for tucking."""
    sheets = [_stuffing(parent, i, material)]
    spec = LEAVES[i]
    for j, (t, y, angle, strip) in enumerate((
        (.21, -.63, -.38, _CARROT), (.26, .63, -.39, _RADISH),
        (.39, -.36, .61, _SCALLION), (.54, -.73, -.64, _RADISH),
        (.61, .44, -.41, _CARROT), (.71, -.78, .33, _CARROT),
        (.84, -.36, -.51, _SCALLION),
    )):
        sheets.append(_matchstick(parent, i, j, t*spec.length, y + t*spec.sweep,
                                  angle+.31*np.sin(i*3+j), strip))
    return sheets


def tissue_material():
    material = mat('#95bc4f').copy()
    tree = material.node_tree
    tissue = tree.nodes.new('ShaderNodeVertexColor')
    tissue.layer_name = 'Tissue'
    tree.links.new(tissue.outputs['Color'], tree.nodes['Principled BSDF'].inputs['Base Color'])
    return material


def napa_quarter(loc, *, stuffed=True):
    """Return the heel assembly and the sheets of each brined leaf, inside out."""
    root = group('Stuffed napa quarter' if stuffed else 'Salted napa quarter', loc)
    heel = box('Cut heel', (.12, 0, 1.56), (1.26, 2.74, 3.09), '#eee6b5', .41, root)
    heel['role'] = 'soft'
    material = tissue_material()
    return root, [leaf(root, i, material, stuffed=stuffed) for i in range(len(LEAVES))]


def fresh_quarter():
    """A ninety-degree sector of a tight head, axis along X at the cut heel.

    The leaves use the same tissue, veins and lengths as the brined quarter.
    Before wilting, their margins meet at the two radial cut planes.
    """
    root = group('Fresh napa quarter')
    grid = np.mgrid[0:1:101j, -1:1:33j]
    azimuth = np.tile(grid[1].ravel(), 2) * pi/4
    material = tissue_material()
    blades = []
    for i, spec in enumerate(LEAVES):
        blade, (s, _, h) = _blade(root, i, material, seasoned=False, grid=grid)
        # The tightly overlapping tips turn back toward the core.
        t = s/spec.length
        belly = .93 + .23*np.sin(np.minimum(.76*pi, s*.104))
        radius = ((spec.radius+.14)*belly - .32*np.tanh(3.1*h))*np.sqrt(1-.93*t**9)
        angle = azimuth * (1-(.11+.086*np.sin(s*3))*t**16)
        tip = .42*t**10*np.sin(9*azimuth+i)
        xyz = np.column_stack((s+tip, radius*np.sin(angle), -radius*np.cos(angle)))
        blade.data.vertices.foreach_set('co', xyz.astype('f').ravel())
        blades.append((blade, xyz))
    heel = sections('Napa stem', [
        [(x, 0, 0), *((x, r*np.sin(a), -r*np.cos(a)) for a in np.linspace(-pi/4, pi/4, 17))]
        for x, r in ((-.79, 2.61), (-.55, 2.94), (.38, 3.27))
    ], '#f2e7b6', root, .075)
    heel['role'] = 'soft'
    return root, blades
