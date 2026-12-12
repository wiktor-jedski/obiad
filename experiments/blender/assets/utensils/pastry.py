"""Turning pastry tools measured at the working surface."""

from math import cos, pi, sin, tau

from core.materials import finish, linear, translucent
from core.palette import BRUSHED_STEEL, MINT, STEEL, TEAL
from core.primitives import arc, ball, box, cyl, group, lathe, mesh, tube

PRESS_RADIUS = .55
DRUM_RADIUS = 2.48


def crimper():
    """Six blunt flutes, on a one-sided yoke so the axle clears the filling."""
    head = group('Pastry crimper')
    n = 60
    rings = []
    for y, bevel in ((-.336, .06), (-.30, .01), (-.27, 0), (.27, 0), (.30, .01), (.336, .06)):
        for i in range(n):
            a = tau*i/n
            radius = PRESS_RADIUS-.01-.105*cos(a*6)-bevel
            rings.append((radius*sin(a), y, -radius*cos(a)))
    faces = [(i*n+j, i*n+(j+1)%n, (i+1)*n+(j+1)%n, (i+1)*n+j) for i in range(5) for j in range(n)]
    faces.extend((tuple(range(n)), tuple(range(5*n, 6*n))))
    wheel = mesh('Fluted press', rings, faces, '#418b84', parent=head, smooth=True)
    cyl('Spindle', (0, -.07, 0), .148, .98, STEEL, .036, head, (pi/2, 0, 0))
    box('Outer yoke', (0, -.442, .38), (.325, .16, 1.18), BRUSHED_STEEL, .076, head)
    ball('Rivet', (0, -.526, 0), (.126, .065, .126), '#f5bc5b', head)
    tube('Crimper neck', [(0, -.442, .81), (0, -.42, .97), (0, -.12, 1.11), (0, 0, 1.23),
                          (0, 0, 1.6)], .12, STEEL, head)
    lathe('Crimper grip', [(0, 1.33), (.24, 1.33), (.31, 1.47), (.3, 1.67), (.249, 1.85),
                            (.34, 3.47), (.38, 4.24), (.33, 4.44), (.23, 4.55), (0, 4.59)],
          '#ad532a', parent=head, n=36)
    cyl('Nickel ferrule', (0, 0, 1.47), .318, .28, BRUSHED_STEEL, .048, head)
    for z in (4.11, 4.23):
        tube('Turned ring', arc(.375, 0, tau, z), .024, '#7b3b24', head)
    return head, wheel


def rolling_pin():
    drum = group('Rolling pin')
    r = DRUM_RADIUS
    # Grain is flush with the contact surface, along the local lathe axis.
    wood = finish('Oiled maple', '#d68845', .42)
    nodes, links = wood.node_tree.nodes, wood.node_tree.links
    scale = nodes.new('ShaderNodeVectorMath')
    scale.operation = 'MULTIPLY'
    scale.inputs[1].default_value = (2.5, 2.5, .091)
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Object'], scale.inputs[0])
    grain = nodes.new('ShaderNodeTexNoise')
    grain.inputs['Scale'].default_value = 1.18
    links.new(scale.outputs[0], grain.inputs['Vector'])
    color = nodes.new('ShaderNodeMixRGB')
    color.inputs[1].default_value = linear('#b4572c')
    color.inputs[2].default_value = linear('#eeaf5e')
    links.new(grain.outputs['Fac'], color.inputs[0])
    links.new(color.outputs[0], nodes['Principled BSDF'].inputs['Base Color'])
    lathe('Maple barrel', [(0, -14), (r-.29, -14), (r-.08, -13.94), (r, -13.76), (r, 13.76),
                           (r-.08, 13.94), (r-.29, 14), (0, 14)], wood, parent=drum).rotation_euler.y = pi/2
    for side in (-1, 1):
        for d in (12.74, 13.09):
            stripe = tube('Barrel stripe', arc(r, 0, tau, d*side, 96), .042, '#925028', drum)
            stripe.rotation_euler.y = pi/2
        cyl('Axle', (side*14.37, 0, 0), .66, 1.03, BRUSHED_STEEL, .08, drum, (0, pi/2, 0))
        grip = lathe('Cherry grip', [(0, 14.44), (.8, 14.44), (.95, 14.64), (.92, 15.13),
                                     (.76, 15.41), (.85, 16.05), (1.09, 18.39), (1.06, 18.75),
                                     (.88, 19.09), (.54, 19.25), (0, 19.3)], '#934420', parent=drum)
        grip.rotation_euler.y = side*pi/2
    return drum


def inverted_glass(radius):
    """Inverted tumbler with the cutting lip exactly at z=0."""
    glass = group('Inverted tumbler')
    r = radius
    tint = translucent('Pale glass', '#72cde9', .23)
    lathe('Tumbler wall', [(0, 8.73), (r-.89, 8.73), (r-.64, 8.71), (r-.49, 8.6),
                           (r-.38, 8.37), (r+.058, .2), (r+.056, .08), (r, .036),
                           (r-.063, .08), (r-.08, .27), (r-.54, 7.59), (r-.61, 7.87),
                           (r-.78, 7.98), (0, 8)], tint, parent=glass)
    tube('Cutting lip', arc(r, 0, tau, .068, 96), .069, MINT, glass)
    for z, size, thickness in ((8.59, r-.515, .102), (7.94, r-.493, .06)):
        tube('Thick glass base', arc(size, 0, tau, z, 80), thickness, '#79b5bb', glass)
    for a in (-2.32, -.79):
        tube('Glass reflection', [((r-.055*z+.06)*cos(a), (r-.055*z+.06)*sin(a), z)
                                  for z in (1.01, 7.43)], .084, '#e9fcfa', glass)
    return glass


def bench_scraper():
    """Straight pastry divider, with a folded grip parallel to the edge."""
    tool = group('Bench scraper')
    box('Steel scraper', (0, 0, 3.71), (.119, 12.4, 7.42),
        finish('Brushed blade', BRUSHED_STEEL, .4, .56), .054, tool)
    box('Ground lip', (0, 0, .143), (.123, 12.4, .286), '#eef8f7', .045, tool)
    box('Divider handle', (0, 0, 7.98), (1.92, 12.64, 2.44), TEAL, .86, tool)
    for y in (-4.62, 4.62):
        cyl('Handle pin', (0, y, 7.95), .3, 1.956, '#eac280', .056, tool, (0, pi/2, 0))
    return tool
