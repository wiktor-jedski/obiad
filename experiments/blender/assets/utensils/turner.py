"""Wooden turner pivoted at its working edge."""

from math import pi

from core.primitives import cutout, group, tube


def wooden_turner(parent=None):
    paddle = group('Wooden turner', parent=parent)
    paddle['body'] = paddle.name
    shape = [(-1.72, 0), (1.72, 0), (1.85, .24), (1.45, 4.3), (.54, 5.62),
             (.54, 14.93), (.42, 15.26), (-.42, 15.26), (-.54, 14.93), (-.54, 5.62),
             (-1.45, 4.3), (-1.85, .24)]
    head = cutout('Turner blade', shape, -.29, .29, '#b67743', paddle, .14)
    head.rotation_euler.x = pi/2
    for x in (-.81, 0, .81):
        tube('Wood grain', [(x, -.279, .79), (x*.74, -.279, 3.97)], .086, '#86452a', paddle)
    return paddle
