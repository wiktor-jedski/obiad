"""Spaghetti alla Carbonara, with a tempered yolk sauce finished off the heat."""

from functools import partial

from operations.pancetta import dice, olive_oil, render_fat
from operations.pasta_emulsion import (
    drain_into_skillet,
    dress,
    off_heat,
    serve_immediately,
)
from operations.pasta_water import reserve
from operations.spaghetti import cook, salt_water
from operations.yolk_sauce import mix_cheeses, temper
from recipes.step import Step

STEPS = {
    1: Step(dice, (
        (1, 'Pancetta*'), (24, 'Blade'), (44, 'Pancetta*'), (77, 'Edge'), (105, 'Pancetta*'),
    ), half_frames=True),
    2: Step(salt_water, (
        (1, 'Boiling water'), (38, 'Salt jar'), (48, 'Salt crystal*'), (89, 'Stock bubble*'),
    ), half_frames=True),
    3: Step(partial(cook, grams=450, with_peas=True), (
        (1, 'Spaghetti*'), (32, 'Spaghetti*'), (71, 'Green pea*'), (105, 'Spaghetti*'),
    ), half_frames=True),
    4: Step(olive_oil, (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    ), half_frames=True),
    5: Step(render_fat, (
        (1, 'Pancetta*'), (24, 'Heat indicator'), (48, 'Pancetta*'), (105, 'Hot oil'),
    ), half_frames=True),
    6: Step(reserve, (
        (1, 'Measure rim'), (21, 'Measure grip'), (59, 'Reserved water'), (105, 'Reserved water'),
    ), half_frames=True),
    7: Step(temper, (
        (1, 'Separated yolk*'), (32, 'Separated yolk*'), (54, 'Pasta water stream'),
        (72, 'Whisk loop*'), (105, 'Yolk sauce'),
    ), half_frames=True),
    8: Step(mix_cheeses, (
        (1, 'Parmesan curl*'), (32, 'Parmesan curl*'), (61, 'Fork neck'), (105, 'Yolk sauce'),
    ), half_frames=True),
    9: Step(drain_into_skillet, (
        (12, 'Spaghetti*'), (34, 'Colander hoop*'), (76, 'Spaghetti*'), (105, 'Spaghetti*'),
    ), half_frames=True),
    10: Step(off_heat, (
        (1, 'Heat indicator'), (32, 'Spaghetti*'), (75, 'Skillet'), (105, 'Heating element'),
    ), half_frames=True),
    11: Step(dress, (
        (24, 'Yolk stream'), (53, 'Spaghetti*'), (66, 'Turner blade'),
        (77, 'Pasta water stream'), (105, 'Spaghetti*'),
    ), half_frames=True),
    12: Step(serve_immediately, (
        (1, 'Ground black pepper'), (24, 'Cracked pepper*'), (54, 'Paddle*'),
        (75, 'Spaghetti.001'), (105, 'Spaghetti.001'),
    ), half_frames=True),
}
