"""Grooved celery ribs and the three lobes of a leafy top."""

from assets.ingredients.board_cuts import DICE_PITCH
from core.materials import mat
from core.primitives import cutout, group, sections, tube


def stalk_piece(parent=None):
    root = group('Celery segment', parent=parent)
    # The deep channel and lighter pith make the cross section crescent shaped.
    profile = [(-.8, .86), (-.68, 1.), (-.5, .96), (-.37, .71), (-.18, .57),
               (.18, .57), (.37, .71), (.5, .96), (.68, 1.), (.8, .86),
               (.71, .44), (.54, .18), (.23, 0), (-.23, 0), (-.54, .18), (-.71, .44)]
    rings = [[(x, y, z) for x, z in profile] for y in (-DICE_PITCH/2, DICE_PITCH/2)]
    rib = sections('Celery rib', rings, '#7dad39', root, .038)
    rib.data.materials.append(mat('#d4ef79'))
    for face in rib.data.polygons[:11]:
        face.material_index = 1
    for x in (-.62, .62):
        tube('String', [(x, -.52, .96), (x, .52, .96)], .048, '#a3cf5d', root)
    return root


def celery_leaf(parent=None, *, tier=1, side=0):
    """One chopped leaflet; stack tiers and offset side leaflets to form a full frond."""
    piece = group('Celery greens', parent=parent)
    widths = ((.06, .48, .41, .69, .56), (.56, .8, .57, .72, .4), (.4, .58, .34, .23, .045))[tier]
    stem = ((.13, .99, 1.24, 1.45, 1.59), (1.59, 1.7, 1.78, 1.85, 1.89),
            (1.89, 1.92, 1.93, 1.92, 1.89))[tier]
    outline = []
    for sign in (-1, 1):
        for i in (range(5) if sign < 0 else reversed(range(5))):
            v = i/4
            x = sign*widths[i]+side*stem[i]
            outline.append((x, (v-.5)*DICE_PITCH))
    cutout('Celery leaf', outline, 0, .11, '#368333' if side else '#489737', piece, .032)
    vein = [(side*x, (i/4-.5)*DICE_PITCH, .105) for i, x in enumerate(stem)]
    tube('Leaf vein', vein, .046, '#93bd52', piece)
    return piece
