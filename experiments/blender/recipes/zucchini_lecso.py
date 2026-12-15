"""Zucchini lecso with fried kielbasa, sweet red peppers and fresh tomatoes."""

from functools import partial

from operations import (
    blanch_tomatoes,
    kielbasa_skillet,
    summer_braise,
    summer_dice,
    summer_produce,
    tomato_braise,
    tomato_rinse,
)
from operations.pepper_prep import halve
from recipes.preparations import PEEL_TWO_ONIONS
from recipes.step import Step

STEPS = {
    1: Step(summer_produce.wash, (
        (13, 'Running water'), (47, 'Bell pepper*'), (81, 'Tea towel'), (105, 'Zucchini*'),
    )),
    2: Step(summer_produce.trim, (
        (1, 'Stalk*'), (24, 'Blade'), (75, 'Edge'), (105, 'Blossom cap*'),
    ), half_frames=True),
    3: Step(partial(halve, count=2), (
        (1, 'Bell pepper half*'), (39, 'Blade'), (68, 'Pepper core*'), (105, 'White rib*'),
    ), half_frames=True),
    4: PEEL_TWO_ONIONS,
    5: Step(summer_dice.dice, (
        (14, 'Zucchini dice*'), (29, 'Sweet pepper dice*'), (64, 'Sweet onion dice*'),
        (80, 'Blade'), (105, 'Kielbasa dice*'),
    ), half_frames=True),
    6: Step(tomato_rinse.scald_and_rinse, (
        (25, 'Water jet'), (44, 'Hot bath'), (59, 'Draining water*'), (87, 'Running water'),
        (105, 'Ripe tomato*'),
    ), half_frames=True),
    7: Step(blanch_tomatoes.peel, (
        (1, 'Tomato peel*'), (38, 'Tomato peel*'), (105, 'Peeled tomato*'),
    ), half_frames=True),
    8: Step(blanch_tomatoes.dice, (
        (1, 'Peeled tomato*'), (38, 'Blade'), (75, 'Blade'), (105, 'Tomato dice*'),
    ), half_frames=True),
    9: Step(kielbasa_skillet.brown, (
        (17, 'Oil stream'), (39, 'Heat indicator'), (58, 'Maple'), (105, 'Kielbasa dice*'),
    ), half_frames=True),
    10: Step(kielbasa_skillet.fry, (
        (17, 'Onion flesh*'), (38, 'Sweet pepper dice*'), (73, 'Turner blade'), (105, 'Kielbasa dice*'),
    ), half_frames=True),
    11: Step(kielbasa_skillet.transfer, (
        (1, 'Skillet'), (35, 'Kielbasa dice*'), (58, 'Sweet pepper dice*'), (105, 'Onion flesh*'),
    ), half_frames=True),
    12: Step(summer_braise.load, (
        (22, 'Zucchini dice*'), (55, 'Bay blade*'), (66, 'Fine salt'), (92, 'Water jet'),
    ), half_frames=True),
    13: Step(summer_braise.press, (
        (2, 'Peeled garlic*'), (33, 'Garlic strands*'), (51, 'Peeled garlic*'), (105, 'Crushed garlic*'),
    ), half_frames=True),
    14: Step(summer_braise.cover, (
        (18, 'Lid collar'), (43, 'Heat indicator'), (65, 'Glass dome'), (105, 'Zucchini dice*'),
    ), half_frames=True),
    15: Step(summer_produce.chop, (
        (1, 'Parsley leaflet*'), (37, 'Blade'), (87, 'Edge'), (105, 'Rosemary needle*'),
    ), half_frames=True),
    16: Step(tomato_braise.fold, (
        (14, 'Tomato dice*'), (32, 'Tomato dice*'), (70, 'Turner blade'), (105, 'Zucchini dice*'),
    ), half_frames=True),
    17: Step(tomato_braise.season, (
        (10, 'Fine salt'), (31, 'Pepper grinder'), (50, 'Sweet paprika'),
        (78, 'Chopped parsley*'), (105, 'Rosemary needle*'),
    ), half_frames=True),
    18: Step(tomato_braise.finish, (
        (1, 'Chopped parsley*'), (40, 'Tomato dice*'), (80, 'Vegetable juices'), (105, 'Zucchini dice*'),
    ), half_frames=True),
}
