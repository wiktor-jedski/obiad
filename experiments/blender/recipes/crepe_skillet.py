"""Thin pan cakes: keto, both croquette wrappers, and spinach."""

from functools import partial

from operations.crepe_heat import heat
from operations.crepe_pour import pour
from operations.crepe_stack import serve, stack
from operations.crepe_turn import cook
from recipes.step import Step


def oil_pan(diameter):
    return Step(partial(heat, diameter=diameter, oil=True), (
        (11, 'Vegetable oil'), (26, 'Brush handle'), (52, 'Heat indicator'),
        (76, 'Brush ferrule'), (105, 'Brushed oil'),
    ), half_frames=True)


def pour_batter(diameter, level, middle, *, extra=(), **options):
    return Step(partial(pour, diameter=diameter, level=level, **options), (
        *extra, (middle, 'Batter stream'), (middle+7, 'Spreading batter'),
        (87, 'Skillet grip'), (105, 'Spreading batter'),
    ), half_frames=True)


def first_side(diameter, *, spinach=False):
    food = 'Spinach crêpe' if spinach else 'Crêpe'
    return Step(partial(cook, diameter=diameter, spinach=spinach, setting=True), (
        (1, food), (24, 'Sizzle*'), (73, 'Turner handle'), (87, 'Flexible blade'),
        (87, food), (105, food),
    ), half_frames=True)


def turn(diameter, *, spinach=False, setting=False):
    food = 'Spinach crêpe' if spinach else 'Crêpe'
    offset = 20 if setting else 0
    return Step(partial(cook, diameter=diameter, spinach=spinach, setting=setting, turning=True), (
        (1, food), (14+offset, 'Flexible blade'), (21+offset, 'Turner handle'),
        (40+offset, food), (49+offset, food), (105, food),
    ), half_frames=True)


def repeat(diameter, count, level):
    return Step(partial(stack, diameter=diameter, count=count, level=level), (
        (14, 'Crêpe'), (25, 'Crêpe'), (38, 'Batter stream'), (65, 'Crêpe.001'),
        (92, 'Skillet grip.003'), (105, f'Crêpe.{count+2:03}'),
    ), half_frames=True)


STEPS = {
    28: {
        2: Step(partial(heat, diameter=27), (
            (1, 'Skillet grip'), (25, 'Low skillet'), (51, 'Heat indicator'), (98, 'Heat indicator'),
        ), half_frames=True),
        3: Step(partial(heat, diameter=27, butter=True), (
            (2, 'Butter pat'), (30, 'Melted butter'), (62, 'Brush ferrule'),
            (78, 'Brush handle'), (105, 'Brushed oil'),
        ), half_frames=True),
        5: pour_batter(27, 2.10, 36, direct=True, extra=((1, 'Batter'), (29, 'Blending vessel'))),
        6: first_side(27),
        7: turn(27),
        8: Step(serve, (
            (24, 'Crêpe.002'), (48, 'Crêpe.002'), (68, 'Maple'),
            (89, 'Walnut kernel*'), (105, 'Walnut kernel*'),
        ), half_frames=True),
    },
    33: {
        23: oil_pan(27),
        24: pour_batter(27, 6.46, 58, stir=True,
                        extra=((19, 'Sauce ladle grip'), (35, 'Carried batter'))),
        25: first_side(27),
        26: turn(27),
        27: repeat(27, 11, 5.94),
    },
    35: {
        12: pour_batter(28, 4.77, 64, oil=True,
                        extra=((14, 'Brush handle'), (27, 'Brushed oil'), (45, 'Carried batter'))),
        13: turn(28, setting=True),
        14: repeat(28, 8, 4.25),
    },
    46: {
        6: oil_pan(24),
        8: pour_batter(24, 4.50, 47, spinach=True,
                       extra=((1, 'Sauce cup'), (23, 'Carried batter'))),
        9: first_side(24, spinach=True),
        10: turn(24, spinach=True),
        11: Step(partial(stack, diameter=24, count=7, covered=True), (
            (1, 'Skillet grip'), (44, 'Spinach crêpe.007'), (67, 'Spinach crêpe.007'),
            (92, 'Enamel knob'), (105, 'Lid collar'),
        ), half_frames=True),
    },
}
