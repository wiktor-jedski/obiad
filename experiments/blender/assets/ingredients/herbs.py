"""A whole bay leaf and chopped parsley, ready to scatter, float or retrieve."""

from core.primitives import cutout, group, tube

BAY_POSITION = (-4.2, 4.46, 1.38)


def bay_leaf(parent, loc=BAY_POSITION, angle=.79):
    leaf = group('Bay leaf', loc, parent)
    leaf['body'] = leaf.name
    leaf.rotation_euler.z = angle
    side = [(-2.51, 0), (-1.86, .61), (-1.13, .92), (-.25, 1.01), (.48, .93),
            (1.21, .71), (2.53, 0)]
    cutout('Bay blade', side + [(x, -y) for x, y in side[-2:0:-1]], -.08, .08, '#71913c', leaf, .05)
    tube('Midrib', [(-2.8, 0, .08), (2.36, 0, .08)], .058, '#c1ce67', leaf)
    for sign in (-1, 1):
        for i in range(4):
            x = i*.77-1.89
            tube('Vein', [(x, 0, .08), (x+.69, sign*(.77-.1*x*x), .08)], .033, '#acbd59', leaf)
    return leaf


def parsley(parent, loc, angle):
    leaf = [(-.09, -.61), (-.13, -.28), (-.56, -.27), (-.78, -.03), (-.54, .08),
            (-.66, .38), (-.24, .26), (-.33, .58), (0, .88), (.27, .61), (.21, .29),
            (.55, .4), (.49, .13), (.78, .01), (.48, -.23), (.09, -.24), (.05, -.6)]
    blade = cutout('Chopped parsley', leaf, -.064, .071, '#469631', parent, .04)
    blade['body'] = blade.name
    blade.location = loc
    blade.rotation_euler.z = angle
    return blade
