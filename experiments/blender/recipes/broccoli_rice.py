"""Rice with minced meat, broccoli and sweet red pepper."""

from functools import partial

from assets.appliances.hob import Heat
from operations.broccoli_prep import divide, wash
from operations.floret_fry import stir_fry
from operations.mince_skillet import brown, season
from operations.pepper_onion import blot, dice
from operations.pepper_prep import halve
from operations.preheat import heat_skillet
from operations.rice_absorption import absorb, add_rice, fold
from operations.serve_vegetable_rice import plate_rice, rest, taste
from operations.tip_mince import reserve
from recipes.preparations import PEEL_ONION, boil_kettle
from recipes.step import Step

STEPS = {
    1: Step(wash, (
        (1, 'Broccoli floret*'), (31, 'Running water'), (63, 'Running water'), (105, 'Broccoli trunk'),
    )),
    2: Step(divide, (
        (1, 'Floret branch*'), (14, 'Blade'), (57, 'Blade'), (105, 'Broccoli floret*'),
    ), half_frames=True),
    3: Step(halve, (
        (1, 'Bell pepper half*'), (18, 'Blade'), (62, 'Pepper core*'), (105, 'Bell pepper half*'),
    ), half_frames=True),
    4: Step(blot, (
        (1, 'Clean pepper*'), (13, 'Running water'), (74, 'Paper towel*'), (105, 'Clean pepper*'),
    )),
    5: PEEL_ONION,
    6: Step(dice, (
        (1, 'Sweet pepper dice*'), (37, 'Blade'), (75, 'Blade'), (105, 'Sweet onion dice*'),
    ), half_frames=True),
    7: Step(partial(heat_skillet, dose=.5), (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    8: Step(brown, (
        (1, 'Mince crumble*'), (32, 'Maple'), (84, 'Turner blade'), (105, 'Mince crumble*'),
    ), half_frames=True),
    9: Step(season, (
        (15, 'Press basket'), (44, 'Soy sauce stream'), (60, 'Pepper jar'),
        (89, 'Turner blade'), (105, 'Mince crumble*'),
    ), half_frames=True),
    10: Step(reserve, (
        (1, 'Mince crumble*'), (48, 'Soy juices'), (65, 'Skillet grip'),
        (105, 'Blending vessel'),
    ), half_frames=True),
    11: Step(partial(heat_skillet, heat=Heat.MEDIUM), (
        (1, 'Skillet'), (31, 'Oil stream'), (52, 'Oil stream'), (105, 'Hot oil'),
    )),
    12: Step(stir_fry, (
        (1, 'Broccoli floret*'), (32, 'Maple'), (72, 'Turner blade'), (105, 'Broccoli floret*'),
    ), half_frames=True),
    13: boil_kettle(750),
    14: Step(add_rice, (
        (1, 'Loose rice*'), (37, 'Vegetable bouillon'), (50, 'Vegetable bouillon.001'),
        (72, 'Water jet'), (90, 'Water jet.001'),
    ), half_frames=True),
    15: Step(absorb, (
        (1, 'Heat indicator'), (32, 'Enamel knob'), (52, 'Lid collar'),
        (88, 'Turner blade'), (105, 'Long grains'),
    )),
    16: Step(fold, (
        (1, 'Blending vessel'), (28, 'Soy juices'), (76, 'Turner blade'), (105, 'Mince crumble*'),
    ), half_frames=True),
    17: Step(taste, (
        (9, 'Sample cup'), (29, 'Scooped grains'), (55, 'Pepper jar'), (82, 'Salt jar'),
    ), half_frames=True),
    18: Step(rest, (
        (6, 'Enamel knob'), (39, 'Lid collar'), (60, 'Skillet grip'), (105, 'Glass dome'),
    )),
    19: Step(plate_rice, (
        (1, 'Enamel knob'), (37, 'Spoon handle'), (81, 'Spoon handle'), (105, 'Long grains.00*'),
    ), half_frames=True),
}
