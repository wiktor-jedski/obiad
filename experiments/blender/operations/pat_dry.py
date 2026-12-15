"""Blot a moist surface with folded kitchen paper, overlapping successive presses."""

from math import ceil, sin

from assets.utensils.paper_towel import paper_towel
from core.materials import linear
from core.motion import key


def pat_dry(top, length=19, width=5, start=1, end=105, *, water=False):
    x, y, z = top
    paper, patches = paper_towel()
    cols, rows = ceil(length/7), ceil(width/8)
    period = (end-start)/(cols*rows+.5)
    for i in range(cols*rows):
        row, col = divmod(i, cols)
        dx = (col-(cols-1)/2)*(length-6)/max(1, cols-1)*(-1)**row
        dy = (row-(rows-1)/2)*(width-7)/max(1, rows-1)
        t = start+i*period
        for phase, h, a in ((0, 3.2, -.24), (.34, 0, 0), (.58, 0, 0), (.91, 2.45, .16)):
            key(paper, t+phase*period, (x+dx, y+dy, z+h), (a, 0, .13*sin(3*i+.4)))
        for j, patch in enumerate(patches):
            base = patch.node_tree.nodes['Principled BSDF'].inputs['Base Color']
            wet = linear(('#d6e4df', '#c4d7d4', '#b2ccca')[j]) if water else patch.diffuse_color
            for phase, p in ((.33, i), (.68, i+1)):
                amount = (p/(cols*rows))**.45
                base.default_value = [v+(w-v)*amount for v, w in zip(linear('#fffdf5'), wet)]
                base.keyframe_insert('default_value', frame=t+phase*period)
    key(paper, end, (x+dx, y+6, z+4), (.34, 0, -.28))
    return paper
