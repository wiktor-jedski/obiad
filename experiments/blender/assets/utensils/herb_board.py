"""Maple herb board with its origin on the pouring edge."""

from core.primitives import box, group, tube


def herb_board():
    tray = group('Herb board')
    box('Maple paddle', (-4.64, 0, -.27), (9.28, 6.95, .54), '#d89f65', .21, tray)
    box('Maple grip', (-10.15, 0, -.27), (2.8, 2.5, .51), '#c38750', .21, tray)
    for y in (-2.87, 2.87):
        tube('Carved groove', [(-8.6, y, 0), (-.28, y, 0)], .052, '#a76b3e', tray)
    return tray
