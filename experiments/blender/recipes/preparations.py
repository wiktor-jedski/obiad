"""Repeated kitchen tasks with the same contact frames across recipes."""

from functools import partial

from operations.aromatic_batches import chop_batches
from operations.garlic_press import press_into_dish
from operations.kettle import boil_water
from operations.peel import peel_aromatics, peel_onions
from operations.peel_and_dice import peel_and_dice
from operations.preheat import preheat_oven
from recipes.step import Step

PREHEAT_OVEN = Step(preheat_oven, (
    (11, 'Selector'), (35, 'Selector.001'), (55, 'Heating element.001'), (94, 'Heating element'),
))
PEEL_ONION = Step(peel_aromatics, (
    (13, 'Onion skin*'), (52, 'Peeled onion'), (105, 'Onion skin*'),
))
PEEL_TWO_ONIONS = Step(peel_onions, (
    (24, 'Onion skin*'), (85, 'Peeled onion*'), (105, 'Onion skin*'),
))
DICE_ONION = Step(partial(peel_and_dice, peeled=True), (
    (11, 'Peeled onion'), (39, 'Blade'), (76, 'Edge'), (105, 'Sweet onion dice*'),
), half_frames=True)
PEEL_AND_DICE = Step(peel_and_dice, (
    (12, 'Onion skin*'), (26, 'Peeled onion'), (68, 'Blade'), (84, 'Walnut handle'),
    (105, 'Sweet onion dice*'),
), half_frames=True)


def peel_onions_and_garlic(*, bulbs, cloves):
    return Step(partial(peel_aromatics, bulbs=bulbs, cloves=cloves), (
        (15, 'Onion skin*'), (50, 'Peeled onion*'), (69, 'Garlic paper*'), (105, 'Peeled garlic*'),
    ))


def chop_onions_and_garlic(*, bulbs, cloves):
    return Step(partial(chop_batches, bulbs=bulbs, cloves=cloves), (
        (1, 'Aromatic*'), (10, 'Edge'), (46, 'Blade'), (105, 'Aromatic*'),
    ), half_frames=True)


def press_garlic(cloves):
    first_press = round(1+.58*91/cloves)
    return Step(partial(press_into_dish, cloves=cloves), (
        (2, 'Peeled garlic*'), (16, 'Press basket'), (first_press, 'Garlic strands*'), (105, 'Crushed garlic*'),
    ), half_frames=True)


def boil_kettle(millilitres):
    return Step(partial(boil_water, millilitres=millilitres), (
        (10, 'Kettle switch'), (23, 'Power indicator'), (67, 'Water bubble*'), (92, 'Rising steam*'),
    ))
