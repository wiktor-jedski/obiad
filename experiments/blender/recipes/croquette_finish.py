"""Meat and mushroom croquettes: from the last crêpe to the hot plate."""

from functools import partial

from assets.ingredients.croquette_filling import MEAT, MUSHROOM
from operations.beat_eggs import beat_pair
from operations.croquette_coat import breading_station, roll_coat
from operations.croquette_fry import pan_to_plate
from operations.croquette_spoon import spread_meat
from operations.croquette_wrap import fold, spread
from recipes.step import Step


def _dip(eggs):
    return Step(partial(roll_coat, eggs=eggs), (
        (1, 'Rolled crêpe'), (22, 'Egg wash'), (44, 'Rolled crêpe'),
        (65, 'Paddle*'), (105, 'Rolled crêpe'),
    ), half_frames=True)


def _bread(eggs):
    return Step(partial(roll_coat, eggs=eggs, crumbs=True), (
        (1, 'Rolled crêpe'), (22, 'Paddle*'), (44, 'Breadcrumbs'),
        (65, 'Rolled crêpe'), (105, 'Rolled crêpe'),
    ), half_frames=True)


STEPS = {
    33: {
        29: Step(spread_meat, (
            (1, 'Spoon bowl'), (22, 'Savoury filling'), (40, 'Spoon bowl'),
            (65, 'Spoon handle'), (84, 'Savoury filling'), (105, 'Savoury filling'),
        ), half_frames=True),
        30: Step(partial(fold, spec=MEAT), (
            (1, 'Savoury filling'), (22, 'Crêpe'), (44, 'Savoury filling'),
            (65, 'Crêpe'), (84, 'Crêpe'), (105, 'Crêpe'),
        ), half_frames=True),
        31: Step(partial(beat_pair, eggs=3), (
            (1, 'Raw yolk*'), (22, 'Whisk loop*'), (44, 'Custard streak*'),
            (84, 'Whisk grip'), (105, 'Beaten eggs'),
        )),
        32: _dip(3),
        33: _bread(3),
        34: Step(partial(pan_to_plate, fry=True, serve=False), (
            (1, 'Rolled crêpe*'), (12, 'Hot oil'), (28, 'Turner lip'), (65, 'Turner grip'),
            (84, 'Rolled crêpe'), (105, 'Rolled crêpe*'),
        ), half_frames=True),
        35: Step(partial(pan_to_plate, fry=False, serve=True), (
            (1, 'Rolled crêpe*'), (36, 'Turner rib*'), (65, 'Rolled crêpe*'),
            (105, 'Clear beet soup'), (105, 'Rolled crêpe*'),
        ), half_frames=True),
    },
    35: {
        15: Step(spread, (
            (1, 'Spatula handle'), (22, 'Savoury filling'), (37, 'Spatula blade'),
            (65, 'Savoury filling'), (105, 'Crêpe'),
        ), half_frames=True),
        16: Step(partial(fold, spec=MUSHROOM, roll=False), (
            (1, 'Savoury filling'), (36, 'Crêpe'), (65, 'Savoury filling'), (105, 'Crêpe'),
        )),
        17: Step(partial(fold, spec=MUSHROOM, sides=False), (
            (1, 'Savoury filling'), (22, 'Crêpe'), (44, 'Crêpe'), (76, 'Crêpe'),
            (105, 'Crêpe'), (105, 'Rolled crêpe*'),
        ), half_frames=True),
        18: Step(breading_station, (
            (1, 'Raw yolk*'), (22, 'Whisk loop*'), (65, 'Scoop grip'),
            (74, 'Falling breadcrumbs'), (105, 'Beaten eggs'), (105, 'Breadcrumbs'),
        ), half_frames=True),
        19: _dip(2),
        20: _bread(2),
        21: Step(partial(pan_to_plate, fry=True, serve=True), (
            (1, 'Hot oil'), (22, 'Rolled crêpe'), (44, 'Turner grip'), (58, 'Rolled crêpe*'),
            (74, 'Rolled crêpe*'), (105, 'Rolled crêpe*'),
        ), half_frames=True),
    },
}
