"""Draw across a staggered row of links, slitting only the taut outer casing."""

from math import atan, cos

from assets.cookware.board import board
from assets.ingredients.white_sausage import HEIGHT, SCORES, SLOPE, white_sausage
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import key


def board_spot(i):
    x = (i-2)*5.62
    return x, x*SLOPE, 0


def score_links(view):
    board()
    tool = knife()
    angle = atan(SLOPE)
    for i in range(5):
        link = white_sausage(strikes=[8+24*cut+3*i for cut in range(4)])
        link.location = board_spot(i)
    for i, score in enumerate(SCORES):
        hit = 8+24*i
        for dt, rise in ((-7, 3.2), (-2, .4), (-1, 0), (13, 0), (14, .2), (17, 3.2)):
            x = -11.24-7.82*cos(angle)+5.62*dt/3 if -2 <= dt <= 14 else -18 if dt < 0 else 10
            key(tool, hit+dt, (x, score+SLOPE*x, HEIGHT-.44+rise), (0, 0, angle))
    key(tool, 105, (1.3, 5.12, 8.29), (0, 0, angle))
    camera((-.9, .7, 3.9), 69, 50 if view == 'main' else 66, -8)
