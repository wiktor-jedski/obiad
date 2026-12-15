"""Large soup cuts and intact aromatic sprigs, before and after the stock boil."""

from math import cos, pi, sin, sqrt, tau

from assets.ingredients.board_cuts import vegetable_round
from assets.ingredients.herbs import parsley
from assets.ingredients.peels import CARROT, CELERIAC, ONION_R, Root
from assets.ingredients.stock_onion import onion_wedge
from core.materials import mat, tint
from core.primitives import cyl, group, sections, tube

PARSLEY = Root('parsley root', 1.77, 10, '#fff3cd', ('#b48e5a', '#8e673a', '#d2ab78'), 1.01)


def root_cut(root, index, parent=None, *, whole=False, peeled=True):
    """Two contiguous 5 cm lengths; the quarter celeriac sits on a cut plane."""
    piece = group(root.name.title()+' chunk', parent=parent)
    piece['body'] = piece.name
    rings = []
    quarter = root == CELERIAC
    span = root.length if whole else root.length/2
    for k in range(17):
        y = (.499-k*.998/16)*span
        u = .5-y/root.length if whole else (.5-y/span+index)/2
        r, _, _ = root.cross_section(u)
        if quarter:
            ring = [(r*cos(j*pi/48), y, r*sin(j*pi/48)) for j in range(25)]
            ring.append((0, y, 0))
        else:
            ring = [(r*cos(j*tau/32), y, r*(1+sin(j*tau/32))) for j in range(32)]
        rings.append(ring)
    skin = sections('Peeled '+root.name if peeled else 'Unpeeled '+root.name, rings,
                    root.flesh if peeled else root.shades[0], piece, .032)
    if quarter:
        skin.data.materials.append(mat('#ffefd1'))
        for face in skin.data.polygons:
            if face.index < 2 or (face.index-2)%26 >= 24:
                face.material_index = 1
    else:
        for ring in (rings[0], rings[-1]):
            r, y, _ = ring[0]
            cyl('Root core', (0, y, r), .47*r, .008, '#ffc35d' if root == CARROT else '#e3ca83',
                parent=piece, rot=(pi/2, 0, 0))
    return piece


def leek(parent=None):
    piece = group('Leek section', parent=parent)
    piece['body'] = piece.name
    for i in range(8):
        vegetable_round((0, 1.08*(i-3.5), 0), i, leek=True).parent = piece
    return piece


def sprig(parent=None, *, lovage=False):
    piece = group('Lovage' if lovage else 'Parsley', parent=parent)
    piece['body'] = piece.name
    tube('Herb stem', [(0, -3.4, .11), (.13, -1.6, .11), (0, .4, .11), (0, 2.8, .11)],
         .094, '#83b43d', piece)
    for i in range(5):
        side = 0 if i == 4 else (-1)**i
        y = -.76+1.62*(i//2)
        if side:
            tube('Petiole', [(0, y-.4, .11), (.92*side, y, .11)], .071, '#85ba3a', piece)
        if lovage:
            rings = []
            for k in range(9):
                h = k/8
                w = (.064+.73*sqrt(sin(h*pi)))*(.84 if k%2 else 1)
                rings.append([(w*cos(a), h*2.08-.52, .12*sin(a)+.21*h*h)
                              for a in (j*tau/12 for j in range(12))])
            leaf = sections('Lovage blade', rings, '#267644', piece)
            leaf.location = (side, y+.33, .125)
            leaf.rotation_euler.z = -.83*side
        else:
            leaf = parsley(piece, (side, y+.24, .12), -.68*side)
            leaf.name = 'Parsley leaflet'
            leaf['body'] = piece.name
    return piece


def bulb_half(parent=None, *, charred=False, browning=False):
    half = group('Onion half', parent=parent)
    half['body'] = half.name
    for sign in (-1, 1):
        wedge = onion_wedge(sign)
        wedge.parent = half
    if charred or browning:
        for i, radius in enumerate((.58, 1.14, 1.96, 2.62, 3.13)):
            burnt = '#572d17' if i%2 else '#351f19'
            color = tint(burnt, [(24, '#ffefbc'), (62, burnt)]) if browning else burnt
            for j in range(3):
                start = .86*i+2.09*j
                path = [(radius*cos(a), radius*sin(a), .09) for a in
                        (start+.087*k for k in range(20-j))]
                tube('Charred ring', path, .116, color, half)
        color = tint('#ad642f', [(27, '#fff9dc'), (64, '#ad642f')]) if browning else '#ad642f'
        cyl('Caramelised face', (0, 0, .021), ONION_R-.09, .052, color, .01, half)
    return half
