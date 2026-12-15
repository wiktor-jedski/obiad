"""Four eggs gently set in a skillet of peppers, tomato and feta."""

from functools import partial

from operations.blanch_tomatoes import chill, dice, peel, scald, score
from operations.crumble_cheese import crumble_cheese
from operations.dice_peppers import dice as dice_pepper
from operations.mince_clove import mince
from operations.pepper_onion import blot
from operations.pepper_prep import halve
from operations.poach_in_wells import poach
from operations.preheat import heat_skillet
from operations.tomato_skillet import base
from recipes.preparations import PEEL_AND_DICE
from recipes.step import Step

STEPS = {
    1: PEEL_AND_DICE,
    2: Step(halve, (
        (1, 'Bell pepper half*'), (18, 'Blade'), (62, 'Pepper core*'), (105, 'Bell pepper half*'),
    ), half_frames=True),
    3: Step(blot, (
        (1, 'Clean pepper*'), (13, 'Running water'), (74, 'Paper towel*'), (105, 'Clean pepper*'),
    )),
    4: Step(partial(dice_pepper, onion=True), (
        (1, 'Sweet pepper dice*'), (15, 'Blade'), (75, 'Edge'), (105, 'Sweet onion dice*'),
    ), half_frames=True),
    5: Step(mince, (
        (11, 'Garlic paper*'), (32, 'Peeled garlic'), (62, 'Blade'), (105, 'Garlic flesh*'),
    ), half_frames=True),
    6: Step(crumble_cheese, (
        (1, 'Twaróg curd*'), (42, 'Twaróg curd*'), (105, 'Twaróg curd*'),
    ), half_frames=True),
    7: Step(score, (
        (13, 'Blade'), (45, 'Scored cross*'), (85, 'Blade'), (105, 'Scored cross*'),
    ), half_frames=True),
    8: Step(scald, (
        (12, 'Ripe tomato*'), (48, 'Water jet'), (73, 'Water jet'), (105, 'Hot bath'),
    ), half_frames=True),
    9: Step(chill, (
        (5, 'Paddle*'), (39, 'Ripe tomato*'), (65, 'Pivot'), (105, 'Cold bath'),
    ), half_frames=True),
    10: Step(peel, (
        (1, 'Tomato peel*'), (38, 'Tomato peel*'), (105, 'Peeled tomato*'),
    ), half_frames=True),
    11: Step(dice, (
        (1, 'Peeled tomato*'), (38, 'Blade'), (75, 'Blade'), (105, 'Tomato dice*'),
    ), half_frames=True),
    12: Step(partial(heat_skillet, dose=1.5), (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    13: Step(partial(base, stage=13), (
        (1, 'Onion flesh*'), (32, 'Maple'), (74, 'Turner blade'), (105, 'Sweet pepper dice*'),
    ), half_frames=True),
    14: Step(partial(base, stage=14), (
        (10, 'Minced garlic*'), (28, 'Maple'), (66, 'Turner blade'), (105, 'Minced garlic*'),
    ), half_frames=True),
    15: Step(partial(base, stage=15), (
        (23, 'Tomato dice*'), (38, 'Sweet paprika'), (44, 'Cayenne'), (61, 'Salt jar'),
        (72, 'Pepper jar'), (89, 'Turner blade'), (105, 'Tomato reduction'),
    ), half_frames=True),
    16: Step(partial(base, stage=16), (
        (1, 'Tomato dice*'), (43, 'Turner blade'), (77, 'Bubble*'), (105, 'Tomato reduction'),
    )),
    17: Step(partial(base, stage=17), (
        (12, 'Crumbled feta*'), (44, 'Maple'), (72, 'Crumbled feta*'), (105, 'Crumbled feta*'),
    ), half_frames=True),
    18: Step(partial(base, stage=18), (
        (16, 'Spoon bowl'), (41, 'Spoon bowl'), (66, 'Spoon bowl'), (91, 'Spoon bowl'),
        (105, 'Tomato reduction'),
    ), half_frames=True),
    19: Step(partial(poach, stage=19), (
        (11, 'Broken eggshell*'), (24, 'Raw yolk'), (49, 'Raw yolk.001'),
        (74, 'Raw yolk.002'), (105, 'Raw yolk*'),
    ), half_frames=True),
    20: Step(partial(poach, stage=20), (
        (1, 'Albumen*'), (32, 'Enamel knob'), (65, 'Lid collar'), (105, 'Albumen*'),
    ), half_frames=True),
    21: Step(partial(poach, stage=21), (
        (1, 'Lid collar'), (17, 'Enamel knob'), (64, 'Maple'),
        (105, 'Chopped parsley*'), (105, 'Raw yolk*'),
    ), half_frames=True),
}
