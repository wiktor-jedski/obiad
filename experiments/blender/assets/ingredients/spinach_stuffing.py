"""Heaped spoonfuls of chopped spinach, with a lower and upper packing surface."""

from math import cos, sin, sqrt, tau

from mathutils.bvhtree import BVHTree

from assets.ingredients.baby_spinach import ribbons
from assets.ingredients.dice import onion_dice
from assets.ingredients.pepper_halves import HEIGHT
from assets.utensils.tablespoon import ASPECT, INTERIOR
from core.primitives import group, sections

# Rings from the low centre to the lip and back in across the crown.
_PROFILE = (*INTERIOR, (1.69, .56), (1.47, 1.08), (1.12, 1.43), (.69, 1.65), (0, 1.71))


def _cavity(shell):
    tree = BVHTree.FromPolygons([v.co for v in shell.data.vertices],
                                [tuple(p.vertices) for p in shell.data.polygons])

    def floor(x, y):
        return tree.ray_cast((x, y, HEIGHT+.1), (0, 0, -1))[0].z

    return floor


def _packed(floor, r, a, z, upper):
    x, y = 2.51*r*cos(a), 3.08*r*sin(a)
    lower = floor(x, y)
    middle = max(lower, HEIGHT-.94+.23*(1-r*r))
    top = HEIGHT+.2+.72*(1-r*r)+.073*sin(11*a+3*r)*r
    lo, hi = (middle, top) if upper else (lower, middle)
    # At the outside circumference the two skins meet halfway up the layer.
    return x, y, lo+(hi-lo)*(.5+.5*min(1, max(-1, z*3)))


def _loose(x, y, z, index):
    # Neighbouring servings still touch one another in the frying pan.
    return x*(1.97+.16*sin(index+2*y)), y*1.28+.17*sin(x+index), .63*max(0, z+.65)


def spoonful(shell, index, *, carried=False):
    """The underside touches the sampled inside wall, never a flat virtual shelf."""
    floor = _cavity(shell)
    upper = index%2
    root = group('Spinach portion', parent=None if carried else shell)
    root['role'] = 'soft'
    held, resting, pressed = [], [], []
    for radius, z in _PROFILE:
        ring, flat, packed = [], [], []
        for j in range(32):
            a = tau*j/32
            r = max(.01, radius/INTERIOR[-1][0])
            crinkle = .04*sin(8*a+7*r+index) if z > 0 else 0
            x, y = (radius or .017)*cos(a)*ASPECT, (radius or .017)*sin(a)
            ring.append((x*.97, y*.97, z+crinkle))
            flat.append(_loose(x, y, z+crinkle, index))
            packed.append(_packed(floor, r, a, z, upper))
        held.append(ring)
        resting.append(flat)
        pressed.append(packed)
    bed = sections('Wilted spinach', resting if carried else pressed, '#215728', root)
    bed.data.shade_smooth()
    shapes = []
    if carried:
        bed.shape_key_add(name='Gathered leaves')
        for name, rings in (('In the spoon', held), ('Pressed into shell', pressed)):
            shape = bed.shape_key_add(name=name)
            for vertex, co in zip(shape.data, (p for ring in rings for p in ring)):
                vertex.co = co
            shapes.append(shape)
    toppings = []
    for i in range(17):
        a, r = i*2.4+index, .75*sqrt((i+.5)/17)
        onion = i%4 == 2
        if onion:
            piece = onion_dice(root, pulp='#edb055', peel='#c6792d')
            piece.scale = (.47, .47, .47)
        else:
            piece = ribbons(root, i+index, adding=False)
            piece.scale = (.68, .68, .48)
        piece.rotation_euler.z = a+1.5
        x, y = 2.68*r*cos(a), 1.71*r*sin(a)
        crown = 1.68-1.42*r*r
        packed = _packed(floor, r, a, 1, upper)
        if carried:
            toppings.append((piece, _loose(x, y, crown, index), (x, y, crown), packed))
        else:
            piece.location = packed
    return root, shapes, toppings
