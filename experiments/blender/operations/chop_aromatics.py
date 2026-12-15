"""Chop a red onion and a separate row of parsley sprigs on a fixed board."""

from math import sin

from assets.ingredients.board_cuts import DICE_PITCH, aromatic_die
from assets.ingredients.salad_sections import CHOP, parsley_section
from core.motion import key
from operations.cut import draw, station


def onion_and_parsley(view):
    tool = station()
    root = -4.85
    sprigs = 4.12
    strikes = [(10+i*10, root+DICE_PITCH*i, 10) for i in range(5)]
    strikes += [(64+i*10, sprigs+CHOP*i, 10) for i in range(4)]
    draw(tool, strikes, 5.2, initial_chops=len(strikes))
    for i in range(6):
        y = root+DICE_PITCH*(i-.5)
        hit = strikes[min(4, i)][0]
        for j in range(6):
            die = aromatic_die((-2, y, 0), i, j, 6, 6, 3.52, '#a33970', onion=True)
            key(die, hit, die.location, (0, 0, 0))
            dx = (2.5-j)*(2.17+.47*sin(i))+.48*sin(i+j)
            key(die, hit+7, (-2+dx, y-1.11*(5-i), 0), (0, 0, .13*sin(3*i+2*j)))
    chop_parsley(sprigs, strikes[5:])


def chop_parsley(sprigs, strikes):
    """Release each sprig section on the matching knife stroke."""
    for col in range(4):
        for i in range(5):
            x, y = -6.94+3.46*col, sprigs+CHOP*(i-.5)
            leaf = parsley_section((x, y, 0), i, col)
            hit = strikes[min(3, i)][0]
            key(leaf, hit, leaf.location, (0, 0, 0))
            dx = (col-1.5)*(.62+.52*(4-i))+.17*sin(i+col)
            key(leaf, hit+8, (x+dx, y-.44*(4-i), 0), (0, 0, .23*sin(col+2*i)))
